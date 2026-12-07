"""Exercise the opt-in Docker module through Copier copy and update."""

import os
import shutil
import subprocess
import sys
from textwrap import dedent

import pytest
from conftest import ROOT, TAG, commit_all, git
from copier import run_copy, run_update
from yaml import safe_load

NEXT_TAG = "v0.0.2"
DOCKER_FILES = {"packages.nix", "image.nix"}


def render(source, project, answers):
    run_copy(
        str(source),
        project,
        data=answers,
        defaults=True,
        vcs_ref=TAG,
    )


def assert_docker_enabled(project, management_tools=False):
    nix = project / "nix"
    assert nix.is_dir()
    expected = DOCKER_FILES | ({"pkgs"} if management_tools else set())
    assert {file.name for file in nix.iterdir()} == expected
    flake = (project / "flake.nix").read_text()
    assert "image = import ./nix/image.nix {" in flake
    assert "inherit pkgs;" in flake
    assert "inherit (inputs) nixpkgs;" in flake
    assert "import ./nix/packages.nix pkgs" in flake
    definition = (nix / "image.nix").read_text()
    assert "import ./packages.nix pkgs" in definition
    assert definition.startswith("{ pkgs, nixpkgs }:")
    root_definition = (ROOT / "nix/image.nix").read_text()
    for image_definition in (definition, root_definition):
        assert 'tag = "dev"' in image_definition
        assert "'dev:x:1000:1000:Dev:/tmp:/bin/sh'" in image_definition
        assert "'dev:x:1000:'" in image_definition
        assert 'User = "1000:1000"' in image_definition
    assert '"org.opencontainers.image.title" = "demo-project dev environment";' in definition
    assert '"org.opencontainers.image.title" = "Scaffolder dev environment";' in root_definition
    assert '"TMPDIR=/tmp"' in definition
    assert '"io.github.shuretokki.scaffolder.nixpkgs-revision" = nixpkgs.rev;' in definition
    builder = (project / "justfile").read_text()
    assert '[script("sh")]\n[unix]\nimage *args:' in builder
    assert "# Build and load the dev image on Linux or WSL." in builder
    assert '--no-update-lock-file --print-out-paths "path:/build-context#$1"' in builder
    recipe = (ROOT / "parts/integrations/docker/just-recipes.just.jinja").read_text().strip()
    assert recipe in builder
    assert recipe in (ROOT / "justfile").read_text()
    assert not (project / "scripts/build-image").exists()
    assert (project / "flake.lock").is_file()
    assert not (project / "devenv.lock").exists()
    guide = (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
    assert 'CONTAINER_ENGINE="$engine" just image' in guide
    assert "just image [package] [context...]" in guide
    assert "Both default builds load `demo-project:dev`." in guide


@pytest.mark.parametrize("docker_answer", [{}, {"docker_development": False}])
def test_docker_is_off_by_default(tmp_path, scratch_template, answers, docker_answer):
    project = tmp_path / "project"
    render(scratch_template, project, {**answers, **docker_answer})

    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["docker_development"] is False
    assert {file.name for file in (project / "nix").iterdir()} == {"packages.nix"}
    assert not (project / "scripts").exists()
    assert "image *args:" not in (project / "justfile").read_text()
    assert not (project / "devenv.lock").exists()
    assert not (project / "flake.lock").exists()
    assert "./nix/image.nix" not in (project / "flake.nix").read_text()
    assert "Linux container" not in (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("management_tools", [False, True])
def test_render_docker_module(tmp_path, scratch_template, answers, management_tools):
    project = tmp_path / "project"
    render(
        scratch_template,
        project,
        {**answers, "docker_development": True, "management_tools": management_tools},
    )

    assert_docker_enabled(project, management_tools)
    packages = (project / "nix/packages.nix").read_text()
    assert ("pkgs.beads" in packages) is management_tools
    guide = (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
    assert ("Linux-backed volume" in guide) is management_tools
    assert ("demo-project:dev bd bootstrap --yes" in guide) is management_tools


def test_docker_render_starts_with_the_same_lock(tmp_path, scratch_template, answers):
    projects = [tmp_path / "first", tmp_path / "second"]
    for project in projects:
        render(scratch_template, project, {**answers, "docker_development": True})

    first, second = (project / "flake.lock" for project in projects)
    assert first.read_bytes() == second.read_bytes()


@pytest.fixture
def image_recipe(tmp_path, scratch_template, answers, monkeypatch):
    if sys.platform != "linux":
        pytest.skip("The image recipe runs on Linux or WSL")
    just = shutil.which("just")
    assert just, "Install just to test the image recipe."
    project = tmp_path / "project"
    render(scratch_template, project, {**answers, "docker_development": True})
    monkeypatch.setenv("CONTAINER_ENGINE", "unavailable")

    def run(*args):
        return subprocess.run([just, "image", *args], cwd=project, capture_output=True, text=True)

    return project, run


@pytest.mark.parametrize(("args", "package", "extra_files"), [
    ((), "image", {}),
    (("deploy", "dist", "./generated/site assets/"), "deploy", {
        "dist/index.html": "page", "generated/site assets/main.css": "styles",
    }),
])
def test_image_passes_package_and_context_to_engine(image_recipe, tmp_path, monkeypatch, args, package, extra_files):
    project, run = image_recipe
    for name, content in extra_files.items():
        file = project / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content)

    engine = tmp_path / "podman"
    engine.write_text(dedent("""\
        #!/bin/sh
        set -eu
        case $1 in
            run)
                context=${6%:/build-context:ro,Z}
                printf '%s\\n' "${13}"
                cd "$context"
                find . -type f -print | sort
                ;;
            load)
                [ "$2" = -i ]
                cat "$3"
                ;;
            *) exit 1 ;;
        esac
        """))
    engine.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("CONTAINER_ENGINE", "podman")

    result = run(*args)
    assert result.returncode == 0, result.stderr
    loaded_package, *files = result.stdout.splitlines()
    assert loaded_package == package
    assert set(files) == {
        "./flake.nix", "./flake.lock", "./nix/image.nix", "./nix/packages.nix",
        *(f"./{file}" for file in extra_files),
    }


@pytest.mark.parametrize(("path", "message"), [
    ("dist", "Missing dist/ directory. Create it before running just image."),
    ("linked", "Refusing a symlinked linked/ build context."),
    ("linked/assets", "Refusing a symlinked linked/ build context."),
    ("output", "Expected regular files in output/."),
    ("../outside", "Expected a project-relative build context directory: ../outside"),
    ("/outside", "Expected a project-relative build context directory: /outside"),
])
def test_image_rejects_invalid_context_before_engine(image_recipe, path, message):
    project, run = image_recipe
    (project / "output/assets").mkdir(parents=True)
    (project / "linked").symlink_to("output", target_is_directory=True)
    (project / "output/link").symlink_to("assets", target_is_directory=True)
    result = run("deploy", path)
    assert result.returncode != 0
    assert message in result.stderr


@pytest.mark.parametrize(("arg", "status", "stream"), [
    ("--help", 0, "stdout"), ("--unknown", 2, "stderr"), ("", 2, "stderr"),
])
def test_image_argument_usage_before_engine(image_recipe, arg, status, stream):
    _, run = image_recipe
    result = run(arg)
    assert result.returncode == status
    assert "just image [package] [context...]" in getattr(result, stream)


@pytest.mark.parametrize("existing_lock", [False, True])
def test_update_enables_docker_preserving_native_routes(tmp_path, scratch_template, answers, existing_lock):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    render(source, project, {**answers, "platforms": ["linux", "macos", "windows"]})
    flake = project / "flake.nix"
    assert "./nix/image.nix" not in flake.read_text()
    downstream = '  description = "Downstream description";\n'
    flake.write_text(flake.read_text().replace("  inputs = {\n", downstream + "  inputs = {\n"))
    mise = project / ".config/mise.toml"
    native_mise = mise.read_bytes()
    checks = project / ".github/workflows/checks.yml"
    native_checks = checks.read_bytes()
    template_lock = (source / "parts/integrations/docker/files/flake.lock").read_bytes()
    downstream_lock = template_lock + b"\n"
    lock = project / "flake.lock"
    if existing_lock:
        lock.write_bytes(downstream_lock)
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Customize the rendered flake")

    (source / "parts/integrations/release/files/version.txt").write_text("0.0.2\n")
    commit_all(source, "Tag the next template version")
    git(source, "tag", NEXT_TAG)
    run_update(
        dst_path=project,
        data={"docker_development": True},
        defaults=True,
        overwrite=True,
    )

    assert_docker_enabled(project)
    assert downstream in flake.read_text()
    assert lock.read_bytes() == (downstream_lock if existing_lock else template_lock)
    assert "aarch64-darwin" in flake.read_text()
    assert "devShells.default" in flake.read_text()
    assert mise.read_bytes() == native_mise
    assert checks.read_bytes() == native_checks
    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["_commit"] == NEXT_TAG
    assert saved["docker_development"] is True
    assert not list(project.rglob("*.rej"))
    assert "<<<<<<<" not in flake.read_text()

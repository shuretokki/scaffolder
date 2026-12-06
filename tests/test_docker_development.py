"""Exercise the opt-in Docker module through Copier copy and update."""

import shutil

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
        unsafe=True,
        skip_tasks=True,
        vcs_ref=TAG,
    )


def assert_docker_enabled(project):
    nix = project / "nix"
    assert nix.is_dir()
    assert {file.name for file in nix.iterdir()} == DOCKER_FILES
    assert "image = import ./nix/image.nix" in (
        project / "flake.nix"
    ).read_text()
    assert "import ./nix/packages.nix pkgs" in (project / "devenv.nix").read_text()
    definition = (nix / "image.nix").read_text()
    assert "import ./packages.nix pkgs" in definition
    assert "builtins.readFile ../devenv.lock" in definition
    assert 'User = "1000:1000"' in definition
    assert '"TMPDIR=/tmp"' in definition
    assert "wrapper.locked.rev" in definition
    assert "upstream.locked.rev" in definition
    assert (project / "scripts/build-image").is_file()
    assert (project / "devenv.lock").is_file()
    assert "Linux container" in (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("docker_answer", [{}, {"docker_development": False}])
def test_docker_is_off_by_default(tmp_path, scratch_template, answers, docker_answer):
    project = tmp_path / "project"
    render(scratch_template, project, {**answers, **docker_answer})

    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["docker_development"] is False
    assert {file.name for file in (project / "nix").iterdir()} == {"packages.nix"}
    assert not (project / "scripts").exists()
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

    assert_docker_enabled(project)
    packages = (project / "nix/packages.nix").read_text()
    assert ("pkgs.beads" in packages) is management_tools
    guide = (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
    assert ("Linux-backed volume" in guide) is management_tools


def test_docker_render_starts_with_the_same_lock(tmp_path, scratch_template, answers):
    projects = [tmp_path / "first", tmp_path / "second"]
    for project in projects:
        render(scratch_template, project, {**answers, "docker_development": True})

    for name in ("devenv.lock", "flake.lock"):
        first, second = (project / name for project in projects)
        assert first.read_bytes() == second.read_bytes()


def test_template_devenv_lock_matches_root():
    assert (ROOT / "template/devenv.lock").read_bytes() == (ROOT / "devenv.lock").read_bytes(), (
        "Copy the root devenv.lock to template/devenv.lock after running devenv update."
    )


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
    template_lock = (source / "template/flake.lock").read_bytes()
    template_devenv_lock = (source / "template/devenv.lock").read_bytes()
    downstream_lock = template_lock + b"\n"
    downstream_devenv_lock = template_devenv_lock + b"\n"
    lock = project / "flake.lock"
    devenv_lock = project / "devenv.lock"
    if existing_lock:
        lock.write_bytes(downstream_lock)
        devenv_lock.write_bytes(downstream_devenv_lock)
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Customize the rendered flake")

    (source / "template/version.txt").write_text("0.0.2\n")
    commit_all(source, "Tag the next template version")
    git(source, "tag", NEXT_TAG)
    run_update(
        dst_path=project,
        data={"docker_development": True},
        defaults=True,
        overwrite=True,
        unsafe=True,
        skip_tasks=True,
    )

    assert_docker_enabled(project)
    assert downstream in flake.read_text()
    assert lock.read_bytes() == (downstream_lock if existing_lock else template_lock)
    assert devenv_lock.read_bytes() == (downstream_devenv_lock if existing_lock else template_devenv_lock)
    assert "aarch64-darwin" in flake.read_text()
    assert "devShells.default" in flake.read_text()
    assert mise.read_bytes() == native_mise
    assert checks.read_bytes() == native_checks
    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["_commit"] == NEXT_TAG
    assert saved["docker_development"] is True
    assert not list(project.rglob("*.rej"))
    assert "<<<<<<<" not in flake.read_text()

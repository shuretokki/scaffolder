"""Exercise the opt-in Docker module through Copier copy and update."""

import shutil

import pytest
from conftest import TAG, commit_all, git
from copier import run_copy, run_update
from yaml import safe_load

NEXT_TAG = "v0.0.2"
DOCKER_FILES = {"check-tools.nix", "development-image.nix"}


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
    assert "development-image = import ./nix/development-image.nix" in (
        project / "flake.nix"
    ).read_text()
    assert "import ./nix/check-tools.nix" in (project / "devenv.nix").read_text()
    assert "./check-tools.nix" in (project / "nix/development-image.nix").read_text()
    assert "Linux container" in (project / ".github/CONTRIBUTING.md").read_text()


@pytest.mark.parametrize("docker_answer", [{}, {"docker_development": False}])
def test_docker_is_off_by_default(tmp_path, scratch_template, answers, docker_answer):
    project = tmp_path / "project"
    render(scratch_template, project, {**answers, **docker_answer})

    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["docker_development"] is False
    assert not (project / "nix").exists()
    assert not (project / "flake.lock").exists()
    assert "development-image" not in (project / "flake.nix").read_text()
    assert "Linux container" not in (project / ".github/CONTRIBUTING.md").read_text()


@pytest.mark.parametrize("management_tools", [False, True])
def test_render_docker_module(tmp_path, scratch_template, answers, management_tools):
    project = tmp_path / "project"
    render(
        scratch_template,
        project,
        {**answers, "docker_development": True, "management_tools": management_tools},
    )

    assert_docker_enabled(project)
    definition = (project / "nix/development-image.nix").read_text()
    assert ("beads" in definition) is management_tools
    guide = (project / ".github/CONTRIBUTING.md").read_text()
    assert ("Linux-backed volume" in guide) is management_tools


def test_docker_render_starts_with_the_same_lock(tmp_path, scratch_template, answers):
    projects = [tmp_path / "first", tmp_path / "second"]
    for project in projects:
        render(scratch_template, project, {**answers, "docker_development": True})

    first, second = (project / "flake.lock" for project in projects)
    assert first.read_bytes() == second.read_bytes()


@pytest.mark.parametrize("existing_lock", [False, True])
def test_update_enables_docker_preserving_native_routes(tmp_path, scratch_template, answers, existing_lock):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    render(source, project, {**answers, "platforms": ["linux", "macos", "windows"]})
    flake = project / "flake.nix"
    assert "development-image" not in flake.read_text()
    downstream = '  description = "Downstream description";\n'
    flake.write_text(flake.read_text().replace("  inputs = {\n", downstream + "  inputs = {\n"))
    mise = project / ".config/mise.toml"
    native_mise = mise.read_bytes()
    checks = project / ".github/workflows/checks.yml"
    native_checks = checks.read_bytes()
    template_lock = (source / "template/flake.lock").read_bytes()
    downstream_lock = template_lock + b"\n"
    lock = project / "flake.lock"
    if existing_lock:
        lock.write_bytes(downstream_lock)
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
    assert "aarch64-darwin" in flake.read_text()
    assert "devShells.default" in flake.read_text()
    assert mise.read_bytes() == native_mise
    assert checks.read_bytes() == native_checks
    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["_commit"] == NEXT_TAG
    assert saved["docker_development"] is True
    assert not list(project.rglob("*.rej"))
    assert "<<<<<<<" not in flake.read_text()

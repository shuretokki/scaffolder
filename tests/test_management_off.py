"""Turning the management tools off keeps the management folders and drops the tool lines."""

import tomllib

from conftest import TAG, commit_all, git
from copier import run_copy, run_update

FOLDERS = [".beads", "docs/spec/ideas"]
TOOL_LINES = ["./pkgs/specscore.nix", "pkgs.beads"]


def render(project, source, answers):
    run_copy(
        str(source),
        project,
        data={**answers, "management_tools": True, "platforms": ["linux", "windows"]},
        defaults=True,
        vcs_ref=TAG,
    )


def test_management_off(tmp_path, scratch_template, answers):
    """An update with management_tools false leaves the folders in place."""
    project = tmp_path / "project"
    render(project, scratch_template, answers)
    packages = project / "nix/packages.nix"
    for line in TOOL_LINES:
        assert line in packages.read_text(), line

    for name in FOLDERS:
        folder = project / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "existing.txt").write_text("Existing project data\n")

    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    run_update(
        answers_file=".config/.copier.yml",
        dst_path=project,
        data={"management_tools": False},
        defaults=True,
        overwrite=True,
        vcs_ref=TAG,
    )
    assert not (project / ".config/just/pm.just").exists()

    for name in FOLDERS:
        assert (project / name / "existing.txt").read_text() == "Existing project data\n"
    assert not (project / "okf.toml").exists()
    for line in TOOL_LINES:
        assert line not in packages.read_text(), line


def test_render_uses_pm_module(tmp_path, scratch_template, answers):
    """The render uses the pm module with the existing management_tools answer."""
    project = tmp_path / "project"
    render(project, scratch_template, answers)
    assert (project / ".config/just/pm.just").exists()
    assert not (project / ".config/just/management.just").exists()
    assert not (project / "tracker.just").exists()
    assert "mod pm" in (project / "justfile").read_text()
    saved_answers = (project / ".config" / ".copier.yml").read_text()
    assert "management_tools: true" in saved_answers
    assert "tracker_tools" not in saved_answers
    for file in project.rglob("*"):
        if file.is_file():
            assert "okf" not in file.name.lower(), file
            assert b"okf" not in file.read_bytes().lower(), file


def test_render_without_management_has_no_lychee_remaps(tmp_path, scratch_template, answers):
    project = tmp_path / "project"
    run_copy(
        str(scratch_template),
        project,
        data={**answers, "management_tools": False},
        defaults=True,
        vcs_ref=TAG,
    )

    config = tomllib.loads((project / ".config/text/lychee.toml").read_text(encoding="utf-8"))
    assert config["remap"] == []
    assert not (project / "lychee.toml").exists()

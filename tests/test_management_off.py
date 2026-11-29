"""Turning the management tools off keeps the management folders and drops the tool lines."""

from conftest import TAG, commit_all, git, update_project

FOLDERS = [".beads", "openspec", "okf.toml"]
TOOL_LINES = ["okf-rs", "pkgs.openspec", "brAssets"]


def test_management_off(copie, scratch_template, answers):
    """An update with management_tools false leaves the folders in place."""
    first = copie.copy(
        extra_answers={**answers, "management_tools": True, "platforms": ["linux"]},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert first.exit_code == 0, first.exception
    project = first.project_dir
    for name in FOLDERS:
        assert (project / name).exists(), name
    assert "okf-rs" in (project / "devenv.nix").read_text()

    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(project, {**answers, "management_tools": False, "platforms": ["linux"]})
    assert saved["management_tools"] is False

    for name in FOLDERS:
        assert (project / name).exists(), name
    devenv = (project / "devenv.nix").read_text()
    for line in TOOL_LINES:
        assert line not in devenv, line


def test_render_has_no_tracker_name(copie, scratch_template, answers):
    """A render names the answer, module and group management and holds no tracker key."""
    result = copie.copy(
        extra_answers={**answers, "management_tools": True, "platforms": ["linux"]},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    project = result.project_dir
    assert (project / "management.just").exists()
    assert not (project / "tracker.just").exists()
    assert "mod management" in (project / "justfile").read_text()
    assert "tracker_tools" not in (project / ".copier-answers.yml").read_text()

"""Turning the tracker tools off keeps the tracker folders and drops the tool lines."""

from conftest import TAG, commit_all, git, update_project

FOLDERS = [".beads", "openspec", "okf.toml"]
TOOL_LINES = ["okf-rs", "pkgs.openspec", "brAssets"]


def test_tracker_off(copie, scratch_template, answers):
    """An update with tracker_tools false leaves the folders in place."""
    first = copie.copy(
        extra_answers={**answers, "tracker_tools": True, "platforms": ["linux"]},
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

    saved = update_project(project, {**answers, "tracker_tools": False, "platforms": ["linux"]})
    assert saved["tracker_tools"] is False

    for name in FOLDERS:
        assert (project / name).exists(), name
    devenv = (project / "devenv.nix").read_text()
    for line in TOOL_LINES:
        assert line not in devenv, line

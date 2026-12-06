"""Adding a platform through copier update changes only the files for that platform."""

from conftest import TAG, commit_all, git, update_project

ALLOWED = {
    ".copier-answers.yml",
    ".gitattributes",
    ".github/workflows/checks.yml",
    ".gitignore",
    "REUSE.toml",
    "nix/packages.nix",
    "AGENTS.md",
    ".github/CONTRIBUTING.md",
    "justfile",
    ".config/mise.toml",
}


def test_add_windows(copie, scratch_template, answers):
    """A project rendered with linux gains windows through an update."""
    first = copie.copy(
        extra_answers={**answers, "platforms": ["linux"]},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert first.exit_code == 0, first.exception
    project = first.project_dir
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(project, {**answers, "platforms": ["linux", "windows"]})
    assert saved["platforms"] == ["linux", "windows"]

    git(project, "add", "-A")
    changed = set(git(project, "diff", "--cached", "--name-only").split())
    assert changed <= ALLOWED, changed

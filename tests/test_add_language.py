"""Adding a language through copier update leaves files unrelated to it alone."""

from conftest import TAG, commit_all, git, update_project

ALLOWED = {
    ".copier-answers.yml",
    ".gitattributes",
    ".gitignore",
    "justfile",
    "AGENTS.md",
    ".github/CONTRIBUTING.md",
}


def test_add_python(copie, scratch_template, answers):
    """A project rendered with no language gains python through an update."""
    first = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": []},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert first.exit_code == 0, first.exception
    project = first.project_dir
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(
        project, {**answers, "platforms": ["linux"], "languages": ["python"]}
    )
    assert saved["languages"] == ["python"]

    git(project, "add", "-A")
    changed = set(git(project, "diff", "--cached", "--name-only").split())
    assert changed <= ALLOWED, changed

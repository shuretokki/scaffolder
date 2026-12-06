"""Rendered projects get a README that follows the answers and survives an update."""

import subprocess

from conftest import TAG, commit_all, git, update_project


def render(copie, scratch_template, answers, platforms):
    """Render the template with the given platforms and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, "platforms": platforms, "languages": []},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


def test_readme_follows_the_answers(copie, scratch_template, answers):
    """The README keeps the upstream sections and holds the title, the description and the licence holder."""
    project = render(copie, scratch_template, answers, ["linux"])
    text = (project / "README.md").read_text(encoding="utf-8")
    assert text.startswith(f"# {answers['project_name']}\n")
    assert answers["description"] in text
    assert f"© {answers['copyright_holder']}" in text
    assert "Open an issue to ask a question." in text
    for section in ("## Table of Contents", "## Install", "## Usage", "## Contributing", "## License"):
        assert section in text, section


def test_readme_passes_the_checks(copie, scratch_template, answers):
    """The README passes rumdl with the project config and ends with one newline."""
    project = render(copie, scratch_template, answers, ["linux"])
    assert (project / "README.md").read_text().endswith("\n")
    run = subprocess.run(["rumdl", "check", "README.md"], cwd=project, capture_output=True, text=True, check=False)
    assert run.returncode == 0, run.stdout + run.stderr


def test_update_keeps_an_edited_readme(copie, scratch_template, answers):
    """An update leaves a README that the project edited."""
    project = render(copie, scratch_template, answers, ["linux"])
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")
    (project / "README.md").write_text("# My own text\n")
    commit_all(project, "docs: write the readme")
    update_project(project, {**answers, "platforms": ["linux"], "languages": []})
    assert (project / "README.md").read_text() == "# My own text\n"

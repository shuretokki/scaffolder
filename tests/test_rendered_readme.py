"""Rendered projects get a README that follows the answers and survives an update."""

import re
import subprocess
import tomllib
from pathlib import Path

import pytest
import yaml
from conftest import ROOT, TAG, commit_all, git, update_project
from pytest_copie.plugin import Copie


def test_readme_lists_copier_questions() -> None:
    cfg = yaml.safe_load((ROOT / "copier.yml").read_text(encoding="utf-8"))
    names = {key for key, opts in cfg.items() if not key.startswith("_") and opts.get("when") is not False}
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert names == set(re.findall(r"^\| `([a-z0-9_]+)`", text, re.MULTILINE))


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


@pytest.mark.parametrize(
    "holder", ['Alex "AJ" Doe', "A\\B Corp", "A\x07B", "Zoë 山田 & Co", "😀 Labs"],
)
def test_reuse_preserves_copyright_holder(
    copie: Copie, scratch_template: Path, answers: dict[str, object], holder: str
) -> None:
    root = render(copie, scratch_template, {**answers, "copyright_holder": holder}, ["linux"])
    with (root / "REUSE.toml").open("rb") as fp:
        rows = tomllib.load(fp)["annotations"]
    texts = {row["path"][0]: row["SPDX-FileCopyrightText"] for row in rows}
    assert texts[".github/**"][1:] == [holder]
    assert texts[".gitattributes"][1:] == [holder]
    assert texts["AGENTS.md"] == holder
    assert texts["REUSE.toml"] == holder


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

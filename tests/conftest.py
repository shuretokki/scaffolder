"""Shared fixtures for the update-flow tests."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest
from copier import run_update

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_FILES = ["copier.yml", "template", "parts"]
TAG = "v0.0.1"
ANSWERS = {
    "project_name": "demo-project",
    "description": "A project that tests the update flows.",
    "conduct_contact": "conduct@example.org",
    "copyright_holder": "Test Owner",
    "tracker_tools": False,
}

GIT_ENV = {
    "GIT_AUTHOR_NAME": "Test Owner",
    "GIT_AUTHOR_EMAIL": "test@example.org",
    "GIT_COMMITTER_NAME": "Test Owner",
    "GIT_COMMITTER_EMAIL": "test@example.org",
}


def git(path: Path, *args: str) -> str:
    """Run git in a folder and return its output."""
    result = subprocess.run(
        ["git", *args],
        cwd=path,
        env={**os.environ, **GIT_ENV},
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def commit_all(path: Path, message: str) -> None:
    """Stage everything in a folder and commit it."""
    git(path, "add", "-A")
    git(path, "commit", "-q", "-m", message)


def update_project(project: Path, new_answers: dict) -> dict:
    """Run copier update on a rendered project with changed answers and return the new answers.

    The update helper of pytest-copie only passes defaults, which the saved answers override.
    To undo, use copie.update once that helper accepts data.
    """
    worker = run_update(
        dst_path=str(project),
        data=new_answers,
        defaults=True,
        overwrite=True,
        unsafe=True,
        vcs_ref=TAG,
    )
    saved = worker._answers_to_remember()
    return {key: value for key, value in saved.items() if not key.startswith("_")}


@pytest.fixture(scope="session")
def scratch_template(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Copy the template to a scratch folder, commit it and tag it.

    Copier records the template commit in the answers file.
    An update needs that commit to exist, so a dirty working tree cannot serve as the source.
    """
    scratch = tmp_path_factory.mktemp("template")
    for name in TEMPLATE_FILES:
        source = ROOT / name
        if source.is_dir():
            shutil.copytree(source, scratch / name)
        elif source.is_file():
            shutil.copy2(source, scratch / name)
    git(scratch, "init", "-q", "-b", "main")
    commit_all(scratch, "feat: add the template")
    git(scratch, "tag", TAG)
    return scratch.resolve()


@pytest.fixture
def answers() -> dict:
    """Return a fresh copy of the base answers."""
    return dict(ANSWERS)

"""Check which files change when Copier adds Python."""

import subprocess
from pathlib import Path

import pytest
from conftest import TAG, commit_all, git, update_project
from copier import run_copy

ALLOWED = {
    ".config/.copier.yml",
    ".gitattributes",
    ".gitignore",
    "justfile",
    "AGENTS.md",
    ".github/CONTRIBUTING.md",
}
EXISTING_RUFF_CONFIG = (
    b'line-length = 100\n[lint]\nselect = ["F"]\n'
)


@pytest.mark.parametrize(
    ("name", "prefix"),
    [
        ("ruff.toml", ""),
        (".ruff.toml", ""),
        ("pyproject.toml", "tool.ruff."),
    ],
)
def test_add_python(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
    name: str,
    prefix: str,
) -> None:
    """Add Python checks and keep existing Ruff settings."""
    project = tmp_path / "project"
    data = {
        **answers,
        "platforms": ["linux"],
        "languages": [],
    }
    run_copy(
        str(scratch_template),
        project,
        data=data,
        defaults=True,
        vcs_ref=TAG,
    )
    toml = (
        f'[{prefix}lint]\nignore = ["F401"]\n'
        f'[{prefix}format]\nquote-style = "single"\n'
    )
    (project / name).write_text(toml, encoding="utf-8")
    path = project / ".config/ruff.toml"
    path.write_bytes(EXISTING_RUFF_CONFIG)
    (project / "example.py").write_text(
        "import os\n\nvalue = 'example'\n",
        encoding="utf-8",
    )
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(
        project, {"languages": ["python"]}
    )
    assert saved["languages"] == ["python"]
    assert path.read_bytes() == EXISTING_RUFF_CONFIG
    assert (project / name).read_text(
        encoding="utf-8"
    ) == toml
    res = subprocess.run(
        ["just", "python-lint", "python-format-check"],
        cwd=project,
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stdout + res.stderr

    git(project, "add", "-A")
    names = git(project, "diff", "--cached", "--name-only")
    changed = set(names.split())
    ruff = {
        ".config/prek.yaml",
        ".config/ruff-check",
        ".config/ruff.toml",
        ".github/workflows/checks.yml",
        "REUSE.toml",
        "nix/packages.nix",
        "nix/pkgs/ruff.nix",
    }
    assert changed <= ALLOWED | ruff, changed

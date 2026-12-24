"""Check Ruff in rendered Python projects."""

import subprocess
import tomllib
from pathlib import Path

import pytest
from conftest import git
from copier import run_copy


@pytest.fixture
def project(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
) -> Path:
    """Render a Python project without Python sources."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "languages": ["python"]},
        defaults=True,
    )
    git(tmp_path, "init", "-q", "-b", "main")
    return tmp_path


def test_ruff_config(project: Path) -> None:
    with (project / ".config/ruff.toml").open("rb") as fp:
        cfg = tomllib.load(fp)
    assert cfg["line-length"] == 72
    rules = (
        "E F I UP B SIM TC ARG C4 PERF PT "
        "ASYNC FAST S G N LOG RUF"
    )
    codes = cfg["lint"]["select"]
    assert sorted(codes) == sorted(rules.split())


def test_ruff_empty(project: Path) -> None:
    _check(
        project,
        0,
        "just",
        "python-lint",
        "python-format-check",
    )


@pytest.mark.parametrize(
    ("recipe", "source", "diagnostic"),
    [
        ("python-lint", "import os\n", "F401"),
        ("python-format-check", "value=1\n", "reformat"),
    ],
)
def test_ruff_invalid_source(
    project: Path,
    recipe: str,
    source: str,
    diagnostic: str,
) -> None:
    path = project / "bad source.py"
    path.write_text(source, encoding="utf-8")
    assert diagnostic in _check(project, 1, "just", recipe)
    assert path.read_text(encoding="utf-8") == source
    log = _check_hook(project, recipe, path.name)
    assert diagnostic in log
    assert path.read_text(encoding="utf-8") == source


def test_ruff_lint_disables_fix_only(project: Path) -> None:
    (project / "ruff.toml").write_text(
        'fix-only = true\n[lint]\nselect = ["F401"]\n',
        encoding="utf-8",
    )
    path = project / "example.py"
    src = b"import os\n"
    path.write_bytes(src)
    assert "F401" in _check(
        project, 1, "just", "python-lint"
    )
    assert path.read_bytes() == src
    log = _check_hook(project, "python-lint", path.name)
    assert "F401" in log
    assert path.read_bytes() == src


def test_ruff_lint_allows_asserts_in_tests(
    project: Path,
) -> None:
    (project / "tests").mkdir()
    src = "assert __name__\n"
    path = project / "tests/helpers.py"
    path.write_text(src, encoding="utf-8")
    _check(project, 0, "just", "python-lint")
    (project / "example.py").write_text(
        src, encoding="utf-8"
    )
    assert "S101" in _check(
        project, 1, "just", "python-lint"
    )


def test_ruff_manifest_without_settings(
    project: Path,
) -> None:
    (project / "pyproject.toml").write_text(
        '[project]\nname = "demo"\nversion = "0.0.0"\n',
        encoding="utf-8",
    )
    path = project / "example.py"
    items = ", ".join(["1234567890"] * 6)
    path.write_text(
        f"value = [{items}]\n", encoding="utf-8"
    )
    assert "E501" in _check(
        project, 1, "just", "python-lint"
    )
    log = _check_hook(project, "python-lint", path.name)
    assert "E501" in log


def _check_hook(path: Path, recipe: str, name: str) -> str:
    return _check(
        path,
        1,
        "prek",
        "run",
        "-c",
        ".config/prek.yaml",
        recipe,
        "--files",
        name,
    )


def _check(path: Path, code: int, *args: str) -> str:
    res = subprocess.run(
        args,
        cwd=path,
        capture_output=True,
        text=True,
    )
    text = res.stdout + res.stderr
    assert res.returncode == code, text
    return text

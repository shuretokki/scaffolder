"""Exercise config moves across template releases."""

import shutil
from pathlib import Path

import pytest
from conftest import ROOT, TEMPLATE_FILES, commit_all, git
from copier import run_copy, run_update

OLD_TAG = "v0.1.34"
NEW_TAG = "v0.1.35"
ANSWERS_FILE = ".config/.copier.yml"
EDITS = {
    ".config/oxlint.config.ts": (
        ".config/lint/oxlint.config.ts",
        b"\nexport const localOxlint = true;\n",
    ),
    "stylelint.config.mjs": (
        ".config/styles/stylelint.config.mjs",
        b"\nexport const localStylelint = true\n",
    ),
    ".config/playwright.config.ts": (
        ".config/test/playwright.config.ts",
        b"\nexport const localPlaywright = true;\n",
    ),
}


@pytest.fixture(scope="module")
def layout_template(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Put both layout releases in one scratch repository.

    Args:
        tmp_path_factory: Factory for pytest temporary folders.

    Returns:
        Path to a local template repository with both release tags.
    """
    base = tmp_path_factory.mktemp("config-layout-template")
    source = base / "source"
    git(
        base,
        "clone",
        "-q",
        "--single-branch",
        "--no-tags",
        "--branch",
        OLD_TAG,
        str(ROOT),
        str(source),
    )
    for name in TEMPLATE_FILES:
        src = ROOT / name
        dst = source / name
        if src.is_dir():
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        elif src.is_file():
            shutil.copy2(src, dst)
    commit_all(source, "Group template configs by purpose")
    git(source, "tag", NEW_TAG)
    return source


@pytest.mark.parametrize(
    "delete_knip", [False, True], ids=["edits", "deletion"]
)
def test_update_config_layout_preserves_changes(
    tmp_path: Path,
    layout_template: Path,
    answers: dict[str, object],
    delete_knip: bool,
) -> None:
    """Check local edits and committed deletions across config moves.

    Args:
        tmp_path: Folder for project and comparison renders.
        layout_template: Template repository with both release tags.
        answers: Default Copier answers for a test project.
        delete_knip: If true, test a Knip deletion in a nested project.
    """
    selected = {
        **answers,
        "languages": ["typescript"],
        "framework": "sveltekit",
        "integration_strict_styles": True,
        "integration_e2e": True,
    }
    repo = tmp_path / "repo"
    project = repo / "project" if delete_knip else repo
    run_copy(
        str(layout_template),
        project,
        data=selected,
        defaults=True,
        vcs_ref=OLD_TAG,
    )
    assert (project / "htmlvalidate.config.mjs").is_file()
    assert (project / ".config/knip.json").is_file()
    git(repo, "init", "-q", "-b", "main")
    commit_all(repo, "Render an old SvelteKit project")

    for old, (_, edit) in EDITS.items():
        path = project / old
        path.write_bytes(path.read_bytes() + edit)
    if delete_knip:
        (project / ".config/knip.json").unlink()
    commit_all(repo, "Customize project configs")

    run_update(
        dst_path=project,
        answers_file=ANSWERS_FILE,
        defaults=True,
        overwrite=True,
        unsafe=True,
        vcs_ref=NEW_TAG,
    )

    fresh = tmp_path / "fresh"
    run_copy(
        str(layout_template),
        fresh,
        data=selected,
        defaults=True,
        vcs_ref=NEW_TAG,
    )
    for old, (new, edit) in EDITS.items():
        assert not (project / old).exists(), old
        assert (project / new).read_bytes() == (fresh / new).read_bytes() + edit

    html = ".config/styles/htmlvalidate.config.mjs"
    assert not (project / "htmlvalidate.config.mjs").exists()
    assert (project / html).read_bytes() == (fresh / html).read_bytes()

    knip = ".config/lint/knip.json"
    assert not (project / ".config/knip.json").exists()
    assert (fresh / knip).is_file()
    assert (project / knip).is_file() is not delete_knip
    assert not list(project.rglob("*.rej"))
    for path in (project / ".config").rglob("*"):
        if path.is_file():
            assert b"<<<<<<< " not in path.read_bytes(), path


def test_update_config_layout_keeps_project_files(
    tmp_path: Path,
    layout_template: Path,
    answers: dict[str, object],
) -> None:
    """Check configs that a project owns, moved itself or stopped using.

    Args:
        tmp_path: Folder for a test project.
        layout_template: Template repository with both release tags.
        answers: Default Copier answers for a test project.
    """
    run_copy(
        str(layout_template),
        tmp_path,
        data={
            **answers,
            "languages": ["typescript"],
            "integration_e2e": True,
        },
        defaults=True,
        vcs_ref=OLD_TAG,
    )
    git(tmp_path, "init", "-q", "-b", "main")
    commit_all(tmp_path, "Render an old project")
    kept = {
        "stylelint.config.mjs": b"export default {};\n",
        ".config/playwright.config.ts": b"export default {};\n",
    }
    for name, text in kept.items():
        (tmp_path / name).write_bytes(text)
    rule = b"id: no-console\n"
    (tmp_path / ".config/rules/no-console.yml").write_bytes(rule)
    (tmp_path / ".config/lint").mkdir()
    knip = tmp_path / ".config/lint/knip.json"
    (tmp_path / ".config/knip.json").rename(knip)
    commit_all(tmp_path, "Customize project configs")

    run_update(
        dst_path=tmp_path,
        answers_file=ANSWERS_FILE,
        data={"integration_e2e": False},
        defaults=True,
        overwrite=True,
        unsafe=True,
        vcs_ref=NEW_TAG,
    )

    for name, text in kept.items():
        assert (tmp_path / name).read_bytes() == text, name
    rules = tmp_path / ".config/rules"
    assert (rules / "ast-grep/rules/no-console.yml").read_bytes() == rule
    assert [fp.name for fp in rules.glob("*.yml")] == [".semgrep.yml"]
    assert knip.is_file()

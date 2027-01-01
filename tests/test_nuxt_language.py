"""Render Nuxt alone, alongside TypeScript and through updates."""

import importlib.util
import os
import subprocess
from json import loads

import pytest
from conftest import ROOT, TAG, commit_all, git, update_project
from yaml import safe_load

MIGRATION_SPEC = importlib.util.spec_from_file_location(
    "migrate_answers", ROOT / "parts/migrate-split-options.py"
)
MIGRATION = importlib.util.module_from_spec(MIGRATION_SPEC)
MIGRATION_SPEC.loader.exec_module(MIGRATION)

NUXT_FILES = {
    ".config/.copier.yml",
    ".gitattributes",
    ".gitignore",
    ".github/workflows/checks.yml",
    ".config/text/typos.toml",
    ".config/text/yamllint.yaml",
    "nix/packages.nix",
    "AGENTS.md",
    "justfile",
    ".github/CONTRIBUTING.md",
}
JS_FILES = safe_load((ROOT / "parts/languages/js-toolchain/files.yml").read_text())
NUXT_CONFIGS = safe_load((ROOT / "parts/languages/nuxt/files.yml").read_text())
TAILWIND_FILES = safe_load(
    (ROOT / "parts/integrations/tailwind-lint/files.yml").read_text()
)
CHECKS = ("typecheck", "lint-ts", "test", "knip", "ast-grep")


def render(copie, scratch_template, answers, languages, framework="none"):
    """Render the template with the given languages and return the project folder."""
    result = copie.copy(
        extra_answers={
            **answers,
            "platforms": ["linux"],
            "languages": languages,
            "framework": framework,
        },
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


@pytest.mark.parametrize(
    ("languages", "framework"),
    [
        (["typescript"], "none"),
        ([], "nuxt"),
        (["typescript"], "nuxt"),
        (["typescript"], "sveltekit"),
        (["python"], "none"),
    ],
    ids=["typescript", "nuxt", "combined", "sveltekit", "python"],
)
def test_optional_frontend_advice_stays_in_template_docs(
    copie,
    scratch_template,
    answers,
    languages,
    framework,
) -> None:
    project = render(copie, scratch_template, answers, languages, framework)
    guide = (project / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
    assert "Optional frontend tooling" not in guide
    assert "Review visual changes" not in guide
    assert "stylelint-declaration-strict-value" not in guide
    assert "PurgeCSS" not in guide


def test_render_with_nuxt(copie, scratch_template, answers):
    """A Nuxt project gets the shell, the ignore lines, the exclusions and the guarded job."""
    project = render(copie, scratch_template, answers, [], "nuxt")
    packages = (project / "nix/packages.nix").read_text()
    assert "pkgs.bun" in packages
    assert "pkgs.nodejs" in packages
    assert "node_modules/" in (project / ".gitignore").read_text()
    assert "*.vue" in (project / ".gitattributes").read_text()
    assert ".nuxt/" in (project / ".config/text/typos.toml").read_text()
    assert ".nuxt/" in (project / ".config/text/yamllint.yaml").read_text()
    workflow = (project / ".github/workflows/checks.yml").read_text()
    assert "  nuxt:" in workflow
    assert "--exclude-path node_modules" in workflow
    assert "package.json" in workflow


@pytest.mark.parametrize(
    ("framework", "languages"),
    [("nuxt", []), ("nuxt", ["typescript"]), ("none", ["typescript"])],
)
def test_javascript_toolchain_composition(
    copie, scratch_template, answers, framework, languages
):
    project = render(copie, scratch_template, answers, languages, framework)
    for path in JS_FILES:
        assert (project / path).is_file(), path
    nuxt = framework == "nuxt"
    for path in NUXT_CONFIGS:
        assert (project / path).is_file() is nuxt, path
    assert (project / "package.json").is_file() is ("typescript" in languages)

    justfile = (project / "justfile").read_text()
    check = next(
        line
        for line in justfile.splitlines()
        if line.startswith('check mode="standard":')
    )
    for recipe in CHECKS:
        assert check.split().count(recipe) == 1
        assert justfile.count(f"\n{recipe}:") == 1
    assert justfile.count('\nformat mode="--write":') == 1
    assert justfile.count("\ncoverage:") == 1
    assert ("eslint . --max-warnings 0" in justfile) is nuxt

    prek = safe_load((project / ".config/prek.yaml").read_text())
    hooks = [hook["id"] for repo in prek["repos"] for hook in repo["hooks"]]
    for hook in ("lint-ts", "typecheck", "commitlint", "check"):
        assert hooks.count(hook) == 1
    attributes = (project / ".gitattributes").read_text()
    assert attributes.splitlines().count("bun.lock linguist-generated=true") == 1
    if nuxt:
        eslint = (project / "eslint.config.mjs").read_text()
        assert "strictTypeChecked" in eslint
        assert "stylisticTypeChecked" in eslint
        assert "./.config/lint/oxlint.config.ts" in eslint
        assert eslint.index("...typedPresets") < eslint.index(
            "oxlint.buildFromConfigFile"
        )
        pins = loads((project / ".config/nuxt/package.json").read_text())[
            "devDependencies"
        ]
        for part in ("js-toolchain", "nuxt"):
            source = ROOT / f"parts/languages/{part}/package.json"
            assert loads(source.read_text())["devDependencies"].items() <= pins.items()


@pytest.mark.skipif(
    os.environ.get("NUXT_RUNTIME") != "1",
    reason="Enable with NUXT_RUNTIME=1",
)
def test_nuxt_checks_before_app_setup(copie, scratch_template, answers) -> None:
    root = render(copie, scratch_template, answers, ["typescript"], "nuxt")
    subprocess.run(["bun", "install"], cwd=root, check=True)
    assert not (root / "nuxt.config.ts").exists()
    cmd = ["just", "typecheck", "lint-ts", "knip", "depcruise"]
    res = subprocess.run(
        cmd, cwd=root, capture_output=True, encoding="utf-8", check=False
    )
    assert res.returncode == 0, res.stdout + res.stderr
    assert "Add nuxt.config.ts to run knip." in res.stdout


def test_render_without_nuxt(copie, scratch_template, answers):
    """A project without nuxt carries no trace of it."""
    project = render(copie, scratch_template, answers, [])
    for name in JS_FILES.keys() | NUXT_CONFIGS.keys():
        assert not (project / name).exists(), name
    for name in NUXT_FILES - {".config/.copier.yml"}:
        text = (project / name).read_text()
        assert "pkgs.bun" not in text, name
        assert "pkgs.nodejs" not in text, name
        assert "bun install" not in text, name
        assert "nuxt" not in text.lower(), name
        assert ("node_modules" in text) is (name == ".config/text/yamllint.yaml"), name


def test_add_nuxt(copie, scratch_template, answers):
    """A project gains nuxt through an update and changes only the files that nuxt touches."""
    project = render(copie, scratch_template, answers, [])
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(
        project,
        {
            **answers,
            "platforms": ["linux"],
            "languages": [],
            "framework": "nuxt",
        },
    )
    assert saved["languages"] == []
    assert saved["framework"] == "nuxt"

    git(project, "add", "-A")
    changed = set(git(project, "diff", "--cached", "--name-only").split())
    want = JS_FILES.keys() | NUXT_CONFIGS.keys() | TAILWIND_FILES.keys()
    assert want <= changed
    assert changed <= NUXT_FILES | want | {
        ".config/prek.yaml",
        ".github/renovate.json",
        "REUSE.toml",
    }, changed


def test_legacy_nuxt_answer_migrates(tmp_path):
    answers = tmp_path / "answers.yml"
    answers.write_text("languages: [nuxt, python]\n", encoding="utf-8")

    MIGRATION.migrate_answers(answers)

    migrated = safe_load(answers.read_text(encoding="utf-8"))
    assert migrated["framework"] == "nuxt"
    assert migrated["languages"] == ["python"]

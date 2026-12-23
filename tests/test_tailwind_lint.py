"""Verify Tailwind lint on copy and update."""

import shutil
from json import loads
from pathlib import Path

import pytest
from conftest import commit_all, git
from copier import run_copy, run_update
from yaml import safe_dump, safe_load

QUESTION = "integration_tailwind_lint"
CONFIG = ".config/lint/tailwind-eslint.config.mjs"
TOOLING_CSS = ".config/lint/tailwind-lint.css"
ANSWERS = ".config/.copier.yml"
NUXT_PINS = ".config/nuxt/package.json"
NUXT_CSS = "app/assets/css/main.css"
PLUGIN = "eslint-plugin-better-tailwindcss"
SVELTE_CONFIG = ".config/lint/svelte-eslint.config.mjs"


@pytest.mark.parametrize(
    ("framework", "languages", "ext"),
    [
        ("none", ["typescript"], "html"),
        ("sveltekit", ["typescript"], "svelte"),
        ("nuxt", [], "vue"),
        ("nuxt", ["typescript"], "vue"),
    ],
)
@pytest.mark.parametrize("lint", [None, False, True])
def test_tailwind_copy(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    framework: str,
    languages: list[str],
    ext: str,
    lint: bool | None,
) -> None:
    """Check which source files and recipes each copy receives."""
    data = {
        **answers,
        "framework": framework,
        "languages": languages,
        "integration_strict_styles": True,
    }
    if lint is not None:
        data[QUESTION] = lint
    run_copy(str(scratch_template), tmp_path, data=data, defaults=True)
    nuxt = framework == "nuxt"
    enabled = nuxt if lint is None else lint
    pkg = tmp_path / (NUXT_PINS if nuxt else "package.json")
    pins = loads(pkg.read_text("utf-8"))["devDependencies"]
    assert pins.get(PLUGIN) == ("4.12.0" if enabled else None)
    assert ("tailwindcss" in pins) is enabled
    assert (tmp_path / CONFIG).is_file() is enabled
    entry = NUXT_CSS if nuxt else "styles/tailwind.css"
    assert not (tmp_path / entry).exists()
    assert (tmp_path / TOOLING_CSS).is_file() is enabled
    reuse = (tmp_path / "REUSE.toml").read_text("utf-8")
    assert entry not in reuse
    assert (TOOLING_CSS in reuse) is enabled
    typed = framework == "sveltekit" or (nuxt and enabled)
    assert pins.get("@babel/core") == ("8.1.8" if typed else None)
    assert pins.get("@babel/eslint-parser") == ("8.1.8" if typed else None)
    knip = loads((tmp_path / ".config/lint/knip.json").read_text("utf-8"))
    assert ("@babel/core" in knip["ignoreDependencies"]) is typed
    if nuxt:
        assert pins["typescript"] == "6.0.3"
        assert pins["typescript-eslint"] == "8.75.0"
        assert ("vue-eslint-parser" in pins) is enabled
        if languages:
            root = loads((tmp_path / "package.json").read_text("utf-8"))
            assert root["devDependencies"]["typescript"] == "7.1.1-rc"
            assert "@babel/core" not in root["devDependencies"]
            assert "@babel/eslint-parser" not in root["devDependencies"]
            assert "vue-eslint-parser" not in root["devDependencies"]
            assert "tailwindcss" not in root["devDependencies"]
            assert PLUGIN not in root["devDependencies"]
    just = (tmp_path / "justfile").read_text("utf-8")
    check = next(line for line in just.splitlines() if line.startswith("check mode="))
    assert check.split().count("lint-tailwind") == int(enabled)
    cmd = f'--config {CONFIG} "**/*.{ext}"'
    cmd += " --no-error-on-unmatched-pattern --max-warnings 0"
    assert (cmd in just) is enabled
    assert f"node {CONFIG}" not in just
    if nuxt and enabled:
        ready = "nuxt.config.ts" if languages else "package.json"
        recipe = just.split("\nlint-tailwind:\n", 1)[1].split("\n\n", 1)[0]
        assert f'if path_exists("{ready}") == "true"' in recipe
    assert not list(tmp_path.rglob(f"*.{ext}"))
    assert "check-styles" in check.split()
    assert ("lint-svelte" in check.split()) is (framework == "sveltekit")
    if framework == "sveltekit":
        cfg = (tmp_path / SVELTE_CONFIG).read_text("utf-8")
        assert 'import tsParser from "@babel/eslint-parser"' in cfg
        assert "export const svelteLanguageOptions" in cfg
        assert "parser: { ts: tsParser }" in cfg
        assert 'parserOpts: { plugins: ["typescript"] }' in cfg
        assert "languageOptions: svelteLanguageOptions" in cfg
    if enabled:
        css = (tmp_path / TOOLING_CSS).read_text("utf-8")
        assert css.strip() == '@import "tailwindcss";'
        cfg = (tmp_path / CONFIG).read_text("utf-8")
        assert f'files: ["**/*.{ext}"]' in cfg
        assert f"../{entry}" in cfg
        assert 'new URL("./tailwind-lint.css", import.meta.url)' in cfg
        assert "existsSync(projectEntry) ? projectEntry : fallback" in cfg
        assert ("languageOptions: svelteLanguageOptions" in cfg) is (
            framework == "sveltekit"
        )
        if nuxt:
            assert 'import tsParser from "@babel/eslint-parser"' in cfg
            assert "parser: vueParser" in cfg
            assert "parser: { ts: tsParser }" in cfg
            assert 'parserOpts: { plugins: ["typescript"] }' in cfg
            assert "typescript-eslint" not in cfg
        assert '"better-tailwindcss/no-conflicting-classes": "error"' in cfg
        assert '"better-tailwindcss/no-unknown-classes": "error"' in cfg
        rule = '"better-tailwindcss/no-concatenated-classes": "error"'
        assert (rule in cfg) is nuxt
        assert cfg.count(': "error"') == (3 if nuxt else 2)


@pytest.mark.parametrize("framework", ["none", "sveltekit"])
def test_tailwind_copy_ignores_ineligible_answer(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    framework: str,
) -> None:
    """Keep Tailwind lint off without TypeScript or Nuxt."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "framework": framework, QUESTION: True},
        defaults=True,
    )
    assert not (tmp_path / CONFIG).exists()
    assert "lint-tailwind" not in (tmp_path / "justfile").read_text("utf-8")


@pytest.mark.parametrize(
    ("opt_out", "existing_css", "python_only"),
    [
        (None, False, False),
        (None, True, False),
        ("saved", False, False),
        ("supplied", False, False),
        pytest.param(None, False, True, id="python-only"),
    ],
)
def test_update_without_trust(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    opt_out: str | None,
    existing_css: bool,
    python_only: bool,
) -> None:
    """Check Nuxt opt-outs and a Python update without migration trust."""
    src = shutil.copytree(scratch_template, tmp_path / "source")
    dst = tmp_path / "project"
    cfg = src / "copier.yml"
    base = src / "parts/languages/nuxt/files/eslint.config.mjs"
    manifest = src / "parts/languages/nuxt/package.json"
    cfg_bytes, base_bytes = cfg.read_bytes(), base.read_bytes()
    pins = manifest.read_text(encoding="utf-8")
    old = safe_load(cfg_bytes)
    old[QUESTION]["when"] = False
    old[QUESTION]["default"] = False
    old.pop("_migrations")
    cfg.write_text(safe_dump(old, sort_keys=False), "utf-8")
    base.write_text(
        f'import tailwind from "{PLUGIN}";\n'
        + base_bytes.decode().replace(
            "export default withNuxt(",
            'export default withNuxt(\n  tailwind.configs["correctness-error"],',
        ),
        encoding="utf-8",
    )
    manifest.write_text(
        pins.replace(
            '"devDependencies": {',
            f'"devDependencies": {{\n    "{PLUGIN}": "4.9.1",',
        ),
        encoding="utf-8",
    )
    commit_all(src, "Render legacy Nuxt lint configuration")
    git(src, "tag", "v0.1.20")
    run_copy(
        str(src),
        dst,
        data={
            **answers,
            **({"languages": ["python"]} if python_only else {"framework": "nuxt"}),
        },
        defaults=True,
        vcs_ref="v0.1.20",
    )
    path = dst / ANSWERS
    saved = safe_load(path.read_text("utf-8"))
    assert QUESTION not in saved
    if not python_only:
        assert PLUGIN in (dst / "eslint.config.mjs").read_text("utf-8")
        assert '"4.9.1"' in (dst / NUXT_PINS).read_text("utf-8")
    if opt_out == "saved":
        saved[QUESTION] = False
        path.write_text(safe_dump(saved), "utf-8")
    entry = dst / NUXT_CSS
    css = b'@import "tailwindcss";\n@utility project-tone { color: teal; }\n'
    if existing_css:
        entry.parent.mkdir(parents=True)
        entry.write_bytes(css)
    git(dst, "init", "-q", "-b", "main")
    commit_all(dst, "Save legacy project")
    cfg.write_bytes(cfg_bytes)
    base.write_bytes(base_bytes)
    manifest.write_text(pins, encoding="utf-8")
    commit_all(src, "Split Tailwind rules from Nuxt ESLint")
    git(src, "tag", "v0.1.21")
    run_update(
        answers_file=ANSWERS,
        dst_path=dst,
        data={QUESTION: False} if opt_out == "supplied" else {},
        defaults=True,
        overwrite=True,
        vcs_ref="v0.1.21",
    )
    after = safe_load(path.read_text("utf-8"))
    assert after["_commit"] != saved["_commit"]
    assert not list(dst.rglob("*.rej"))
    if python_only:
        assert after["languages"] == ["python"]
        assert QUESTION not in after
        assert not (dst / CONFIG).exists()
        assert "lint-tailwind" not in (dst / "justfile").read_text("utf-8")
        return

    enabled = opt_out is None
    assert after[QUESTION] is enabled
    assert (dst / CONFIG).is_file() is enabled
    assert (dst / TOOLING_CSS).is_file() is enabled
    assert entry.is_file() is existing_css
    if existing_css:
        assert entry.read_bytes() == css
        assert NUXT_CSS not in (dst / "REUSE.toml").read_text("utf-8")
    deps = loads((dst / NUXT_PINS).read_text("utf-8"))["devDependencies"]
    assert deps.get(PLUGIN) == ("4.12.0" if enabled else None)
    assert PLUGIN not in (dst / "eslint.config.mjs").read_text("utf-8")
    just = (dst / "justfile").read_text("utf-8")
    assert ("lint-tailwind" in just) is enabled

    if existing_css:
        commit_all(dst, "Save enabled Tailwind lint")
        run_update(
            answers_file=ANSWERS,
            dst_path=dst,
            data={QUESTION: False},
            defaults=True,
            overwrite=True,
            vcs_ref="v0.1.21",
        )
        assert safe_load(path.read_text("utf-8"))[QUESTION] is False
        assert entry.read_bytes() == css
        assert NUXT_CSS not in (dst / "REUSE.toml").read_text("utf-8")
        assert not (dst / TOOLING_CSS).exists()
        assert not (dst / CONFIG).exists()
        assert PLUGIN not in (dst / NUXT_PINS).read_text("utf-8")
        assert "lint-tailwind" not in (dst / "justfile").read_text("utf-8")
        assert not list(dst.rglob("*.rej"))

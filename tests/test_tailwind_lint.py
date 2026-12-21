"""Verify Tailwind lint on copy and update."""

import shutil
from json import loads
from pathlib import Path

import pytest
from conftest import commit_all, git
from copier import run_copy, run_update
from yaml import safe_dump, safe_load

QUESTION = "integration_tailwind_lint"
CONFIG = ".config/tailwind-eslint.config.mjs"
TOOLING_CSS = ".config/tailwind-lint.css"
ANSWERS = ".config/.copier.yml"
NUXT_PINS = ".config/nuxt/package.json"
NUXT_CSS = "app/assets/css/main.css"
PLUGIN = "eslint-plugin-better-tailwindcss"


@pytest.mark.parametrize(
    ("framework", "languages", "ext"),
    [
        ("none", ["typescript"], "html"),
        ("sveltekit", ["typescript"], "svelte"),
        ("nuxt", [], "vue"),
        ("nuxt", ["typescript"], "vue"),
    ],
)
@pytest.mark.parametrize("enabled", [False, True])
def test_tailwind_copy(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    framework: str,
    languages: list[str],
    ext: str,
    enabled: bool,
) -> None:
    """Check which source files and recipes each copy receives."""
    data = {
        **answers,
        "framework": framework,
        "languages": languages,
        "integration_strict_styles": True,
    }
    if enabled:
        data[QUESTION] = True
    run_copy(str(scratch_template), tmp_path, data=data, defaults=True)
    nuxt = framework == "nuxt"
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
    typed = enabled and framework in {"nuxt", "sveltekit"}
    assert pins.get("@babel/core") == ("8.1.8" if typed else None)
    assert pins.get("@babel/eslint-parser") == ("8.1.8" if typed else None)
    if nuxt:
        assert pins["typescript"] == "6.0.3"
        assert pins["typescript-eslint"] == "8.75.0"
        if languages:
            root = loads((tmp_path / "package.json").read_text("utf-8"))
            assert root["devDependencies"]["typescript"] == "7.1.1-rc"
            assert "@babel/core" not in root["devDependencies"]
            assert "@babel/eslint-parser" not in root["devDependencies"]
    just = (tmp_path / "justfile").read_text("utf-8")
    check = next(line for line in just.splitlines() if line.startswith("check mode="))
    assert check.split().count("lint-tailwind") == int(enabled)
    cmd = f'--config {CONFIG} "**/*.{ext}"'
    cmd += " --no-error-on-unmatched-pattern --max-warnings 0"
    assert (cmd in just) is enabled
    assert (f"lint-tailwind:\n    node {CONFIG}\n" in just) is enabled
    assert not list(tmp_path.rglob(f"*.{ext}"))
    assert "check-styles" in check.split()
    assert ("lint-svelte" in check.split()) is (framework == "sveltekit")
    if framework == "sveltekit":
        cfg = (tmp_path / ".config/svelte-eslint.config.mjs").read_text("utf-8")
        assert ('import tsParser from "@babel/eslint-parser"' in cfg) is typed
        assert ("parser: { ts: tsParser }" in cfg) is typed
        assert ('parserOpts: { plugins: ["typescript"] }' in cfg) is typed
        assert ("languageOptions: svelteLanguageOptions" in cfg) is enabled
    if enabled:
        css = (tmp_path / TOOLING_CSS).read_text("utf-8")
        assert css.strip() == '@import "tailwindcss";'
        cfg = (tmp_path / CONFIG).read_text("utf-8")
        assert f'files: ["**/*.{ext}"]' in cfg
        assert f"../{entry}" in cfg
        assert 'new URL("./tailwind-lint.css", import.meta.url)' in cfg
        assert "lstatSync(projectEntry, { throwIfNoEntry: false })" in cfg
        assert cfg.index("statSync(entryPoint).isFile()") < cfg.index(
            'closeSync(openSync(entryPoint, "r"));'
        )
        assert "accessSync" not in cfg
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
    ("opt_out", "existing_css"),
    [(None, False), (None, True), ("saved", False), ("supplied", False)],
)
def test_tailwind_update_legacy_nuxt(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    opt_out: str | None,
    existing_css: bool,
) -> None:
    """Check CSS setup and opt-out behavior when a Nuxt project updates."""
    src = shutil.copytree(scratch_template, tmp_path / "source")
    dst = tmp_path / "project"
    cfg = src / "copier.yml"
    base = src / "parts/languages/nuxt/files/eslint.config.mjs"
    manifest = src / "parts/languages/nuxt/package.json"
    cfg_bytes, base_bytes = cfg.read_bytes(), base.read_bytes()
    pins = manifest.read_text(encoding="utf-8")
    old = safe_load(cfg_bytes)
    old[QUESTION]["when"] = False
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
        data={**answers, "framework": "nuxt"},
        defaults=True,
        vcs_ref="v0.1.20",
    )
    path = dst / ANSWERS
    saved = safe_load(path.read_text("utf-8"))
    assert QUESTION not in saved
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
    commit_all(dst, "Save legacy Nuxt project")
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
        unsafe=True,
        vcs_ref="v0.1.21",
    )
    enabled = opt_out is None
    assert safe_load(path.read_text("utf-8"))[QUESTION] is enabled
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
    assert not list(dst.rglob("*.rej"))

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

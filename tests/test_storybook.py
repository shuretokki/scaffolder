"""Check catalog and browser test options in generated projects."""

import json
import tomllib
from pathlib import Path

import pytest
from conftest import TAG
from copier import run_copy


@pytest.mark.parametrize("pseudo_states", [False, True])
@pytest.mark.parametrize(
    ("framework", "languages", "e2e"),
    [
        ("sveltekit", ["typescript"], False),
        ("sveltekit", ["typescript"], True),
        ("nuxt", [], False),
        ("nuxt", ["typescript"], False),
        ("nuxt", ["typescript"], True),
    ],
)
def test_storybook_enabled(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
    framework: str,
    languages: list[str],
    pseudo_states: bool,
    e2e: bool,
) -> None:
    """Check that browser tests and forced states follow separate options."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "framework": framework,
            "languages": languages,
            "integration_storybook": True,
            "integration_e2e": e2e,
            "integration_tailwind_lint": framework == "nuxt",
            "integration_strict_styles": framework == "sveltekit",
            **({"integration_storybook_pseudo_states": True} if pseudo_states else {}),
        },
        defaults=True,
        vcs_ref=TAG,
    )

    nuxt = framework == "nuxt"
    path = ".config/nuxt/package.json" if nuxt else "package.json"
    pkg = (tmp_path / path).read_text(encoding="utf-8")
    deps = json.loads(pkg)["devDependencies"]
    block = json.dumps(deps, indent=2).replace("\n", "\n  ")
    assert f'  "devDependencies": {block}' in pkg
    addon = "storybook-addon-pseudo-states"
    assert deps["storybook"] == "11.0.7"
    assert deps["@storybook/addon-a11y"] == "11.0.7"
    assert deps["eslint-plugin-storybook"] == "11.0.7"
    assert deps.get(addon) == ("11.0.7" if pseudo_states else None)
    path = ".storybook/main.js"
    main = (tmp_path / path).read_text(encoding="utf-8")
    assert [fp.name for fp in (tmp_path / ".storybook").glob("main.*")] == ["main.js"]
    story = (tmp_path / "stories/CatalogButton.stories.js").read_text(encoding="utf-8")
    assert (addon in main) is pseudo_states
    assert ("export const Hover" in story) is pseudo_states
    assert "@storybook/addon-a11y" in main
    assert "component: CatalogButton" in story
    if nuxt:
        assert deps["@nuxtjs/storybook"] == "11.0.1"
        assert deps["@storybook-vue/nuxt"] == "11.0.1"
        assert deps["@babel/core"] == "8.1.8"
        assert deps["@babel/eslint-parser"] == "8.1.8"
        assert deps["vue-eslint-parser"] == "10.5.1"
        assert deps["eslint-plugin-better-tailwindcss"] == "4.12.0"
        assert deps["tailwindcss"] == "4.3.5"
        assert deps["typescript"] == "6.0.3"
        assert {"nuxt", "vue", "vite", "@storybook/sveltekit"}.isdisjoint(deps)
        assert 'import { defineMain } from "@storybook-vue/nuxt/node"' in main
        assert "export default defineMain({" in main
        assert './CatalogButton.vue"' in story
        fp = tmp_path / "stories/CatalogButton.vue"
        assert fp.is_file()
        assert "{{ label }}" in fp.read_text(encoding="utf-8")
        assert not (tmp_path / "nuxt.config.ts").exists()
    else:
        assert deps["@storybook/sveltekit"] == "11.0.7"
        assert deps["typescript"] == "7.1.1-rc"
        fp = tmp_path / "stories/CatalogButton.svelte"
        assert fp.is_file()
        css = fp.read_text(encoding="utf-8").split("<style>", 1)[1]
        assert "#" not in css
        assert "rem" not in css

    text = (tmp_path / "justfile").read_text(encoding="utf-8")
    check = next(line for line in text.splitlines() if line.startswith("check mode="))
    task = "lint-stories-if-ready" if nuxt else "lint-stories"
    assert check.split().count(task) == 1
    assert ("\ne2e *args:" in text) is e2e
    assert (tmp_path / ".config/test/playwright.config.ts").is_file() is e2e
    root = tmp_path / "package.json"
    assert root.is_file() is ("typescript" in languages)
    if root.is_file():
        pkg = root.read_text(encoding="utf-8")
        deps = json.loads(pkg)["devDependencies"]
        assert ("@playwright/test" in deps) is e2e
        assert deps["typescript"] == "7.1.1-rc"
        if nuxt:
            assert "storybook" not in pkg
    assert "bunx --no-install storybook dev" in text
    assert "bunx --no-install storybook build --disable-telemetry" in text
    lint = text.split("\nlint-stories:\n", 1)[1].split("\n\n", 1)[0]
    assert "process.exit(1)" in lint
    assert (
        "bunx --no-install eslint --config .config/lint/storybook-eslint.config.mjs "
        f'{path} "stories/**/*.stories.js" --max-warnings 0'
    ) in lint
    assert "nuxt.config.ts" not in lint
    assert "typescript-eslint" not in lint
    cfg = (tmp_path / ".config/lint/storybook-eslint.config.mjs").read_text(encoding="utf-8")
    assert 'storybook.configs["flat/recommended"]' in cfg
    assert "typescript-eslint" not in cfg
    fp = tmp_path / ".config/lint/oxlint.config.ts"
    assert f'"{path}"' in fp.read_text(encoding="utf-8")
    if nuxt:
        cfg = "nuxt.config.ts" if languages else "package.json"
        ready = text.split("\nlint-stories-if-ready:\n", 1)[1].split("\n\n", 1)[0]
        assert f'if path_exists("{cfg}") == "true" {{ "just lint-stories" }}' in ready
        assert "Merge devDependencies from .config/nuxt/package.json" in lint
        assert f"--ignore-pattern '{path}'" in text
        assert "--ignore-pattern 'stories/**/*.stories.js'" in text
        assert "--ignore-pattern 'storybook-static/**'" in text
        guide = (tmp_path / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
        assert "Append `@nuxtjs/storybook`" in guide
        assert "Node.js 22" in guide
        assert "bunx --no-install storybook --version" in guide
        if languages:
            assert "Keep your root pin during a routine merge." in guide
            assert "Your Nuxt tooling manifest lists `6.0.3`." in guide
            assert "Nuxt app type checking through `vue-tsc`" in guide

    reuse = tomllib.loads((tmp_path / "REUSE.toml").read_text(encoding="utf-8"))
    paths = {path for cfg in reuse["annotations"] for path in cfg["path"]}
    assert {
        path,
        ".config/lint/storybook-eslint.config.mjs",
        ".storybook/storybook.lock",
        "stories/**",
    } <= paths


@pytest.mark.parametrize(
    ("framework", "languages", "options"),
    [
        ("sveltekit", ["typescript"], {}),
        (
            "sveltekit",
            ["typescript"],
            {"integration_storybook_pseudo_states": True},
        ),
        ("sveltekit", [], {"integration_storybook": True}),
        ("none", ["typescript"], {"integration_storybook": True}),
        ("nuxt", [], {}),
        ("nuxt", ["typescript"], {}),
        (
            "nuxt",
            [],
            {"integration_storybook_pseudo_states": True},
        ),
        (
            "nuxt",
            ["typescript"],
            {
                "integration_storybook": False,
                "integration_storybook_pseudo_states": True,
            },
        ),
    ],
)
def test_storybook_omitted(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
    framework: str,
    languages: list[str],
    options: dict[str, bool],
) -> None:
    """Check that default and unsupported renders omit catalog files."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "framework": framework, "languages": languages, **options},
        defaults=True,
        vcs_ref=TAG,
    )

    assert not (tmp_path / ".storybook").exists()
    assert not (tmp_path / "stories").exists()
    assert not (tmp_path / ".config/lint/storybook-eslint.config.mjs").exists()
    for path in (
        "justfile",
        ".gitignore",
        "REUSE.toml",
        "package.json",
        ".config/nuxt/package.json",
    ):
        out = tmp_path / path
        if out.is_file():
            assert "storybook" not in out.read_text(encoding="utf-8"), path

"""Verify rendered design-token workflows and generated CSS."""

import json
import os
import subprocess
from pathlib import Path

import pytest
from copier import run_copy

TOKEN_SOURCE = "tokens/shared.tokens.json"
STYLE_DICTIONARY_CONFIG = ".config/style-dictionary.json"
GENERATED_CSS = "generated/design-tokens/tokens.css"
TOKEN_TOOL_PINS = {"open-design-tokens": "0.7.0", "style-dictionary": "5.8.1"}


@pytest.mark.parametrize("enabled", [None, False, True])
@pytest.mark.parametrize(
    ("languages", "framework", "manifest", "css_import"),
    [
        (["typescript"], "none", "package.json", GENERATED_CSS),
        (["typescript"], "sveltekit", "package.json", f"../../{GENERATED_CSS}"),
        ([], "nuxt", ".config/nuxt/package.json", f"~~/{GENERATED_CSS}"),
    ],
    ids=["typescript", "sveltekit", "nuxt"],
)
def test_design_tokens_render(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    enabled: bool | None,
    languages: list[str],
    framework: str,
    manifest: str,
    css_import: str,
) -> None:
    """Verify that supported projects receive token files only after opting in."""
    data = {**answers, "languages": languages, "framework": framework}
    if enabled is not None:
        data["integration_design_tokens"] = enabled
    run_copy(str(scratch_template), tmp_path, data=data, defaults=True)

    assert (tmp_path / TOKEN_SOURCE).is_file() is bool(enabled)
    assert (tmp_path / STYLE_DICTIONARY_CONFIG).is_file() is bool(enabled)
    assert not (tmp_path / GENERATED_CSS).exists()
    assert not (tmp_path / ".config/styles/stylelint.config.mjs").exists()
    pkg = json.loads((tmp_path / manifest).read_text(encoding="utf-8"))
    deps = pkg["devDependencies"]
    just = (tmp_path / "justfile").read_text(encoding="utf-8")
    check = next(line for line in just.splitlines() if line.startswith("check "))
    guide = (tmp_path / ".github/CONTRIBUTING.md").read_text(encoding="utf-8")
    ignore = (tmp_path / ".gitignore").read_text(encoding="utf-8")
    reuse = (tmp_path / "REUSE.toml").read_text(encoding="utf-8")
    if enabled:
        assert {key: deps[key] for key in TOKEN_TOOL_PINS} == TOKEN_TOOL_PINS
        assert "check-tokens" in check.split()
        assert "build-tokens: check-tokens" in just
        recipe = just.split("\ncheck-tokens:\n", 1)[1].split("\n\n", 1)[0]
        assert ('if path_exists("package.json") == "true"' in recipe) is (
            framework == "nuxt"
        )
        assert css_import in guide
    else:
        assert TOKEN_TOOL_PINS.keys().isdisjoint(deps)
        assert "check-tokens" not in just and "build-tokens" not in just
        assert "Shared design tokens" not in guide
    assert ("/generated/design-tokens/" in ignore) is bool(enabled)
    assert (TOKEN_SOURCE in reuse) is bool(enabled)
    assert (STYLE_DICTIONARY_CONFIG in reuse) is bool(enabled)


@pytest.mark.parametrize("framework", ["none", "sveltekit"])
def test_design_tokens_without_js(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    framework: str,
) -> None:
    """Verify that projects without JavaScript ignore saved token opt-ins."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "framework": framework,
            "integration_design_tokens": True,
        },
        defaults=True,
    )
    assert not (tmp_path / TOKEN_SOURCE).exists()
    assert not (tmp_path / STYLE_DICTIONARY_CONFIG).exists()
    assert not (tmp_path / "package.json").exists()
    just = (tmp_path / "justfile").read_text(encoding="utf-8")
    assert "check-tokens" not in just and "build-tokens" not in just


@pytest.mark.parametrize(
    ("languages", "framework", "style_dir"),
    [(["typescript"], "none", "src/styles"), ([], "nuxt", "app/assets/css")],
    ids=["typescript", "nuxt"],
)
def test_design_tokens_with_strict_styles(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
    languages: list[str],
    framework: str,
    style_dir: str,
) -> None:
    """Verify that generated CSS uses a separate path from manual token files."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "languages": languages,
            "framework": framework,
            "integration_design_tokens": True,
            "integration_strict_styles": True,
        },
        defaults=True,
    )
    assert (tmp_path / TOKEN_SOURCE).is_file()
    cfg = json.loads((tmp_path / STYLE_DICTIONARY_CONFIG).read_text(encoding="utf-8"))
    css = cfg["platforms"]["css"]
    assert css["buildPath"] + css["files"][0]["destination"] == GENERATED_CSS
    rules = (tmp_path / ".config/styles/stylelint.config.mjs").read_text(encoding="utf-8")
    assert f"{style_dir}/theme.css" in rules
    assert f"{style_dir}/density.css" in rules


@pytest.mark.skipif(
    os.environ.get("DESIGN_TOKENS_RUNTIME") != "1",
    reason="Requires Bun, Node.js, Just and npm registry access",
)
def test_token_recipes_reproduce_css_and_reject_broken_alias(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict,
) -> None:
    """Check repeatable CSS builds and confirm that a broken alias blocks generation."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "languages": ["typescript"],
            "integration_design_tokens": True,
        },
        defaults=True,
    )

    def run(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            args, cwd=tmp_path, capture_output=True, encoding="utf-8", check=False
        )

    res = run("bun", "install")
    assert res.returncode == 0, res.stdout + res.stderr
    res = run("just", "check-tokens")
    assert res.returncode == 0, res.stdout + res.stderr
    res = run("just", "build-tokens")
    assert res.returncode == 0, res.stdout + res.stderr

    css = tmp_path / GENERATED_CSS
    first = css.read_bytes()
    assert b"--color-shared-brand: #336699;" in first
    assert b"--space-shared-unit: 0.5rem;" in first
    assert b"--color-shared-accent: var(--color-shared-brand);" in first
    res = run("just", "build-tokens")
    assert res.returncode == 0, res.stdout + res.stderr
    assert css.read_bytes() == first

    fp = tmp_path / TOKEN_SOURCE
    doc = json.loads(fp.read_text(encoding="utf-8"))
    doc["color"]["shared"]["accent"]["$value"] = "{color.shared.missing}"
    fp.write_text(json.dumps(doc), encoding="utf-8")
    css.unlink()
    for name in ("check-tokens", "build-tokens"):
        res = run("just", name)
        assert res.returncode != 0
        assert "color.shared.missing" in res.stdout + res.stderr
        assert not css.exists()

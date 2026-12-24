"""Check rendered web tooling and its runtime diagnostics."""

import json
import os
import re
import shlex
import subprocess
from pathlib import Path

import pytest
from conftest import ANSWERS, TAG
from copier import run_copy


def _render(src: Path, dst: Path, **options: object) -> Path:
    run_copy(
        str(src),
        dst,
        data={
            **ANSWERS,
            "languages": ["typescript"],
            "integration_strict_styles": True,
            **options,
        },
        defaults=True,
        vcs_ref=TAG,
    )
    return dst


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=cwd,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


@pytest.fixture(scope="module")
def sveltekit_project(
    tmp_path_factory: pytest.TempPathFactory,
    scratch_template: Path,
) -> Path:
    """Render SvelteKit with strict styles and browser tests.

    Args:
        tmp_path_factory: Factory for a directory shared by module tests.
        scratch_template: Path to a tagged Copier template.

    Returns:
        Path to a rendered SvelteKit project before dependency setup.
    """
    return _render(
        scratch_template,
        tmp_path_factory.mktemp("svelte-checks"),
        framework="sveltekit",
        integration_e2e=True,
    )


def test_svelte_code_checks_render(sveltekit_project: Path) -> None:
    """Check settings for SvelteKit, strict styles and browser tests.

    Args:
        sveltekit_project: Rendered project with strict styles and Playwright.
    """
    root = sveltekit_project
    cfg = (root / ".editorconfig").read_text(encoding="utf-8")
    assert "max_line_length = 72" in cfg.splitlines()

    fmt = (root / ".oxfmtrc.json").read_text(encoding="utf-8")
    assert json.loads(fmt)["svelte"] is True

    just = (root / "justfile").read_text(encoding="utf-8")
    assert (
        "svelte-check --tsconfig tsconfig.svelte.json "
        "--fail-on-warnings" in just
    )
    assert 'audit-html folder="build":' in just.splitlines()

    path = root / ".config/test/playwright.config.ts"
    cfg = path.read_text(encoding="utf-8")
    match = re.search(
        r"\bprojects:\s*\[(.*?)^\s*\]", cfg, re.M | re.S
    )
    assert match is not None, cfg
    names = re.findall(
        r"\bname:\s*['\"]([^'\"]+)['\"]", match[1]
    )
    assert sorted(names) == ["desktop", "firefox", "phone"]


def test_plain_typescript_code_checks_render(
    tmp_path: Path, scratch_template: Path
) -> None:
    """Check strict styles for TypeScript without a framework.

    Args:
        tmp_path: Destination for a plain TypeScript render.
        scratch_template: Path to a tagged Copier template.
    """
    root = _render(scratch_template, tmp_path, framework="none")
    fmt = (root / ".oxfmtrc.json").read_text(encoding="utf-8")
    assert "svelte" not in json.loads(fmt)
    just = (root / "justfile").read_text(encoding="utf-8")
    assert 'audit-html folder="dist":' in just.splitlines()


@pytest.mark.skipif(
    os.environ.get("STRICT_STYLES_RUNTIME") != "1",
    reason="Enable with STRICT_STYLES_RUNTIME=1",
)
def test_code_checks_runtime(sveltekit_project: Path) -> None:
    """Check Knip, Oxlint and built HTML with one install.

    Args:
        sveltekit_project: Rendered workspace for dependency setup and probes.
    """
    root = sveltekit_project
    res = _run(root, "bun", "install")
    assert res.returncode == 0, res.stdout + res.stderr

    res = _run(root, "just", "knip")
    assert res.returncode == 0, res.stdout + res.stderr

    _check_oxlint(root)
    _check_built_html(root)


def _check_oxlint(root: Path) -> None:
    just = (root / "justfile").read_text(encoding="utf-8")
    cmd = re.search(r"^ +(bunx --no-install oxlint .+)$", just, re.M)
    assert cmd is not None, just
    args = shlex.split(cmd[1])

    def lint(name: str, code: str) -> subprocess.CompletedProcess[str]:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(code, encoding="utf-8")
        return _run(root, *args, name)

    res = lint(
        "src/probe.ts",
        "export function join(a: string, b: string, "
        "c: string, d: string): string {\n"
        "  const el = document.body as HTMLDivElement;\n"
        "  if (a) {\n"
        "    throw new Error(b);\n"
        "  }\n"
        "  return el.id + c + d;\n"
        "}\n",
    )
    msg = res.stdout + res.stderr
    assert res.returncode != 0, msg
    for rule in (
        "max-params",
        "consistent-type-assertions",
        "prefer-result",
        "strict-boolean-expressions",
    ):
        assert rule in msg, msg

    res = lint(
        "test/unit/probe.test.ts",
        "export function sum(a: number, b: number, "
        "c: number, d: number): number {\n"
        "  return a + b + c + d;\n"
        "}\n",
    )
    msg = res.stdout + res.stderr
    assert res.returncode != 0, msg
    assert "max-params" in msg, msg

    name = "src/doc-probe.ts"
    code = (
        "export function add(a: number, b: number): number {\n"
        "  return a + b;\n"
        "}\n"
    )
    doc = (
        "/**\n"
        " * Add two numbers.\n"
        " *\n"
        " * @param a - First number to add.\n"
        " * @returns Sum of both numbers.\n"
        " */\n"
    )
    res = lint(name, doc + code)
    msg = res.stdout + res.stderr
    assert res.returncode != 0, msg
    assert "(require-param)" in msg, msg

    res = lint(name, code)
    assert res.returncode == 0, res.stdout + res.stderr


def _check_built_html(root: Path) -> None:
    page = (
        '<!doctype html>\n<html lang="en">\n'
        '<head><meta charset="utf-8"><title>Sample</title></head>\n'
        "<body>\n<main>\n<h1>Sample</h1>\n"
        "<p>First line<br>Second line</p> \n"
        '<img src="sample.png" alt="Sample image"{dimensions}>\n'
        '<button type="button" disabled="">Continue</button>\n'
        "</main>\n</body>\n</html>\n"
    )
    path = root / "build/index.html"
    path.parent.mkdir(exist_ok=True)
    args = (
        "bunx",
        "--no-install",
        "html-validate",
        "--config",
        ".config/styles/htmlvalidate.build.config.mjs",
        "build/index.html",
    )
    path.write_text(page.format(dimensions=""), encoding="utf-8")
    res = _run(root, *args)
    msg = res.stdout + res.stderr
    assert res.returncode != 0, msg
    assert "design/img-dimensions" in msg, msg

    html = page.format(dimensions=' width="64" height="64"')
    path.write_text(html, encoding="utf-8")
    res = _run(root, *args)
    assert res.returncode == 0, res.stdout + res.stderr

"""Cover rendering and local use of optional frontend asset checks."""

import json
import os
import subprocess
from pathlib import Path

import pytest
from conftest import TAG
from copier import run_copy
from yaml import safe_load

BUDGET_ANSWER = "integration_asset_budget"
REPORT_ANSWER = "integration_css_report"
BUDGET_PINS = {"@size-limit/file": "14.3.0", "size-limit": "14.3.0"}
REPORT_PINS = {
    "@projectwallace/css-code-quality": "4.0.0",
    "cssstats-cli": "4.0.5",
    "wallace-cli": "5.0.0",
}
BUDGET_SCRIPTS = {"asset-budget": "size-limit --config .size-limit.jsonc"}
REPORT_SCRIPTS = {
    "css-report:wallace": "wallace",
    "css-report:stats": "cssstats",
    "css-report:quality": "node tools/css-code-quality.mjs",
}


@pytest.mark.parametrize(
    ("framework", "languages", "options", "budget", "report"),
    [
        ("none", [], {}, False, False),
        ("none", ["typescript"], {}, False, False),
        ("nuxt", [], {}, False, False),
        ("none", ["python"], {BUDGET_ANSWER: True, REPORT_ANSWER: True}, False, False),
        (
            "none",
            ["typescript"],
            {BUDGET_ANSWER: True, REPORT_ANSWER: False},
            True,
            False,
        ),
        (
            "sveltekit",
            ["typescript"],
            {BUDGET_ANSWER: False, REPORT_ANSWER: True},
            False,
            True,
        ),
        ("nuxt", [], {BUDGET_ANSWER: True, REPORT_ANSWER: True}, True, True),
        (
            "nuxt",
            ["typescript"],
            {
                BUDGET_ANSWER: True,
                REPORT_ANSWER: True,
                "integration_strict_styles": True,
            },
            True,
            True,
        ),
    ],
    ids=[
        "default-no-js",
        "typescript-default",
        "nuxt-default",
        "stale-non-js-answers",
        "typescript-budget-only",
        "sveltekit-report-only",
        "nuxt-only-both",
        "nuxt-typescript-both-with-strict-styles",
    ],
)
def test_frontend_asset_options_render(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
    framework: str,
    languages: list[str],
    options: dict[str, bool],
    budget: bool,
    report: bool,
) -> None:
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "framework": framework, "languages": languages, **options},
        defaults=True,
        vcs_ref=TAG,
    )

    manifests = {
        "package.json": "typescript" in languages,
        ".config/nuxt/package.json": framework == "nuxt",
    }
    assert (tmp_path / ".size-limit.jsonc").is_file() is budget
    assert (tmp_path / "tools/css-code-quality.mjs").is_file() is report
    saved = safe_load((tmp_path / ".config/.copier.yml").read_text(encoding="utf-8"))
    for key, on in ((BUDGET_ANSWER, budget), (REPORT_ANSWER, report)):
        if any(manifests.values()):
            assert saved[key] is on
        else:
            assert key not in saved

    pins = BUDGET_PINS | REPORT_PINS
    scripts = BUDGET_SCRIPTS | REPORT_SCRIPTS
    for name, ships in manifests.items():
        path = tmp_path / name
        assert path.is_file() is ships
        if not ships:
            continue
        pkg = json.loads(path.read_text(encoding="utf-8"))
        dev = pkg["devDependencies"]
        if options.get("integration_strict_styles"):
            assert dev["stylelint"] == "18.2.0"
        assert {key: dev[key] for key in pins.keys() & dev.keys()} == (
            (BUDGET_PINS if budget else {}) | (REPORT_PINS if report else {})
        )
        assert pins.keys().isdisjoint(pkg.get("dependencies", {}))
        if not (budget or report):
            assert "scripts" not in pkg
        cmds = pkg.get("scripts", {})
        assert {key: cmds[key] for key in scripts.keys() & cmds.keys()} == (
            (BUDGET_SCRIPTS if budget else {}) | (REPORT_SCRIPTS if report else {})
        )


@pytest.mark.skipif(
    os.environ.get("FRONTEND_ASSET_RUNTIME") != "1",
    reason="Requires Bun, supported Node.js, and npm registry access",
)
def test_frontend_asset_commands_on_synthetic_build(
    tmp_path: Path, scratch_template: Path, answers: dict[str, object]
) -> None:
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "languages": ["typescript"],
            BUDGET_ANSWER: True,
            REPORT_ANSWER: True,
        },
        defaults=True,
        vcs_ref=TAG,
    )

    def bun(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["bun", *args],
            cwd=tmp_path,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            encoding="utf-8",
            check=False,
            timeout=120,
        )

    res = bun("install")
    assert res.returncode == 0, res.stdout + res.stderr
    res = bun(
        "x", "--no-install", "oxfmt", "--check", ".config/lint/knip.json", "package.json"
    )
    assert res.returncode == 0, res.stdout + res.stderr
    res = bun("run", "asset-budget")
    assert res.returncode != 0
    assert "not be empty" in res.stdout + res.stderr

    css_path = "dist/compiled styles.css"
    path = tmp_path / css_path
    path.parent.mkdir()
    path.write_text(".card { color: red; }\n.empty {}\n", encoding="utf-8")
    cfg = tmp_path / ".size-limit.jsonc"
    for limit, fits in (("1 kB", True), ("1 B", False)):
        cfg.write_text(
            json.dumps([{"path": css_path, "limit": limit}]), encoding="utf-8"
        )
        res = bun("run", "asset-budget")
        assert (res.returncode == 0) is fits, res.stdout + res.stderr
        if not fits:
            assert "size limit has exceeded" in res.stdout + res.stderr

    for cmd, flags in (
        ("css-report:wallace", ("--json",)),
        ("css-report:stats", ()),
    ):
        res = bun("run", "--silent", cmd, css_path, *flags)
        assert res.returncode == 0, res.stdout + res.stderr
        assert json.loads(res.stdout)["rules"]["total"] == 2

    res = bun("run", "--silent", "css-report:quality", css_path)
    assert res.returncode == 0, res.stdout + res.stderr
    rules = json.loads(res.stdout)["performance"]["violations"]
    assert {rule["id"]: rule["value"] for rule in rules}["EmptyRules"] == 1

    path.unlink()
    res = bun("run", "asset-budget")
    assert res.returncode != 0
    assert "find files at" in res.stdout + res.stderr

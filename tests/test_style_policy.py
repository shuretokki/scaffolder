"""Exercise strict style policy against rendered Svelte styles."""

import os
import subprocess
from pathlib import Path

import pytest
from copier import run_copy

from conftest import TAG


@pytest.fixture
def policy_project(
    tmp_path: Path, scratch_template: Path, answers: dict[str, object]
) -> Path:
    """Install lint tooling in a fresh SvelteKit render."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "framework": "sveltekit",
            "languages": ["typescript"],
            "integration_strict_styles": True,
        },
        defaults=True,
        vcs_ref=TAG,
    )
    res = subprocess.run(
        ["bun", "install"], cwd=tmp_path, capture_output=True, text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    return tmp_path


@pytest.mark.skipif(
    os.environ.get("STRICT_STYLES_RUNTIME") != "1",
    reason="Requires Bun, Node.js, and npm registry access",
)
def test_style_policy(policy_project: Path) -> None:
    root = policy_project
    path = root / "src/card.svelte"
    path.parent.mkdir(exist_ok=True)

    def lint(css: str) -> subprocess.CompletedProcess[str]:
        path.write_text(
            f"<style>\n{css}\n</style>\n", encoding="utf-8"
        )
        return subprocess.run(
            [
                "bun", "x", "--no-install", "stylelint",
                "--config", ".config/styles/stylelint.config.mjs",
                "src/card.svelte",
            ],
            cwd=root,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    res = lint(".card { display: grid; }")
    assert res.returncode == 0, res.stdout + res.stderr
    tokens = root / "src/styles"
    tokens.mkdir()
    (tokens / "theme.css").write_text(
        ":root { --color-text: #123; }\n", encoding="utf-8"
    )

    res = lint(
        ".card :global(.icon) { color: var(--color-text); }\n"
        ".box { display: block; display: flow-root; }"
    )
    assert res.returncode == 0, res.stdout + res.stderr
    for css, rule in (
        (".card { color: var(--color-typo); }", "no-unknown-custom-properties"),
        (".a.b.c.d { display: block; }", "selector-max-specificity"),
        ("article section main div p { display: block; }", "selector-max-compound-selectors"),
        ("div.card { display: block; }", "selector-no-qualifying-type"),
        (".a { & b { & c { & d { display: block; } } } }", "max-nesting-depth"),
        (".card { min-width: 0; }", "logical-css/require-logical-properties"),
        (".card { display: block; --local: 0; }", "order/order"),
        ("/* stylelint-disable */\n.card { display: block; }", "Unscoped"),
        (
            "/* stylelint-disable-next-line declaration-no-important */\n"
            ".card { display: block !important; }",
            "Descriptionless",
        ),
        (
            "/* stylelint-disable-next-line declaration-no-important -- fixture */\n"
            ".card { display: block; }",
            "Needless",
        ),
        (
            "/* stylelint-disable-next-line unknown-rule -- fixture */\n"
            ".card { display: block; }",
            "--report-invalid-scope-disables",
        ),
    ):
        res = lint(css)
        msg = res.stdout + res.stderr
        assert res.returncode != 0, msg
        assert rule.lower() in msg.lower(), msg

    (root / ".browserslistrc").write_text("Chrome 49\n", encoding="utf-8")
    res = lint(".card { display: grid; }")
    assert res.returncode == 0, res.stdout + res.stderr
    assert "plugin/no-unsupported-browser-features" in res.stdout + res.stderr

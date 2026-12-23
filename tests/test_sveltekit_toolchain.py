"""Verify route type generation and SvelteKit checks in rendered projects."""

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
from conftest import TAG, commit_all, git, update_project
from copier import run_copy
from yaml import safe_load

SETUP_MESSAGE = (
    "Add vite.config.ts with the sveltekit() plugin to run SvelteKit checks."
)


@pytest.fixture
def sveltekit_project(
    tmp_path: Path, scratch_template: Path, answers: dict[str, object]
) -> Path:
    """Render and return a project directory with SvelteKit checks."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "languages": ["typescript"], "framework": "sveltekit"},
        defaults=True,
        vcs_ref=TAG,
    )
    return tmp_path


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args, cwd=cwd, capture_output=True, encoding="utf-8", check=False
    )


@pytest.mark.skipif(not shutil.which("just"), reason="Requires Just")
def test_sync_svelte_without_app(sveltekit_project: Path) -> None:
    res = _run(sveltekit_project, "just", "sync-svelte")
    assert res.returncode == 0, res.stdout + res.stderr
    assert SETUP_MESSAGE in res.stdout

    path = sveltekit_project / ".config/prek.yaml"
    cfg = safe_load(path.read_text(encoding="utf-8"))
    hook = next(
        entry
        for repo in cfg["repos"]
        for entry in repo["hooks"]
        if entry["id"] == "lint-svelte"
    )
    assert hook["entry"] == "just lint-svelte"

    res = _run(sveltekit_project, "just", "--dry-run", "typecheck", "lint-svelte")
    assert res.returncode == 0, res.stdout + res.stderr
    assert "tsc --noEmit" in res.stderr
    assert "eslint --config" in res.stderr
    assert "--project tsconfig.svelte.json" not in res.stderr
    assert "svelte-check --tsconfig" not in res.stderr


@pytest.mark.skipif(not shutil.which("just"), reason="Requires Just")
@pytest.mark.parametrize("file", ["vite.config.ts", "vite.config.js"])
def test_sveltekit_checks_without_kit(sveltekit_project: Path, file: str) -> None:
    (sveltekit_project / file).touch()
    for name in ("sync-svelte", "typecheck", "lint-svelte"):
        res = _run(sveltekit_project, "just", name)
        assert res.returncode != 0
        assert (
            "Install @sveltejs/kit and run bun install to check this app." in res.stderr
        )


@pytest.mark.parametrize("framework", ["nuxt", "none"])
def test_other_toolchains_omit_svelte_sync(
    tmp_path: Path,
    scratch_template: Path,
    answers: dict[str, object],
    framework: str,
) -> None:
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "framework": framework, "languages": ["typescript"]},
        defaults=True,
        vcs_ref=TAG,
    )
    assert "sync-svelte" not in (tmp_path / "justfile").read_text(encoding="utf-8")
    path = tmp_path / ".config/lint/.dependency-cruiser.cjs"
    assert r"pathNot: String.raw`^src/index\.ts$`" in path.read_text(encoding="utf-8")


def test_depcruise_exempts_sveltekit_entry_points(sveltekit_project: Path) -> None:
    path = sveltekit_project / ".config/lint/.dependency-cruiser.cjs"
    cfg = path.read_text(encoding="utf-8")
    pat = cfg.split("pathNot: String.raw`", 1)[1].split("`", 1)[0]
    for name in (
        "src/index.ts",
        "src/app.d.ts",
        "src/routes/+page.svelte",
        "src/routes/items/[id]/+page.server.ts",
        "src/routes/items/+server.js",
        "src/hooks.server.ts",
        "src/hooks.js",
        "src/service-worker.js",
        "src/service-worker.ts",
        "src/params/nested/item.ts",
    ):
        assert re.search(pat, name), name
    for name in (
        "src/routes/items/helper.ts",
        "src/lib/app.d.ts",
        "src/lib/+page.svelte",
        "src/hooks/helper.ts",
        "src/service-worker.test.ts",
        "src/params.ts",
    ):
        assert not re.search(pat, name), name


def test_update_preserves_sveltekit_app(sveltekit_project: Path) -> None:
    cfg = (sveltekit_project / "tsconfig.json").read_text(encoding="utf-8")
    app = {
        "tsconfig.json": cfg.replace("{", '{\n  "extends": "$app/tsconfig",', 1),
        "vite.config.ts": (
            "import adapter from '@sveltejs/adapter-static';\n"
            "import { sveltekit } from '@sveltejs/kit/vite';\n"
            "export default { plugins: [sveltekit({ adapter: adapter() })] };\n"
        ),
        "src/app.html": "<div>%sveltekit.body%</div>\n",
        "src/routes/+page.svelte": "<h1>Home</h1>\n",
    }
    (sveltekit_project / "src/routes").mkdir(parents=True)
    for name, text in app.items():
        (sveltekit_project / name).write_text(text, encoding="utf-8")
    git(sveltekit_project, "init", "-q")
    commit_all(sveltekit_project, "test: add app")

    answers = update_project(sveltekit_project, {"description": "Updated app."})

    assert answers["framework"] == "sveltekit"
    assert answers["description"] == "Updated app."
    for name, text in app.items():
        assert (sveltekit_project / name).read_text(encoding="utf-8") == text, name


@pytest.fixture
def sveltekit_app(sveltekit_project: Path) -> Path:
    """Install app packages and return a path to project root."""
    res = _run(
        sveltekit_project,
        "bun",
        "add",
        "--dev",
        "@sveltejs/kit@3",
        "svelte@5",
        "vite@8",
        "@sveltejs/vite-plugin-svelte@7",
    )
    assert res.returncode == 0, res.stdout + res.stderr
    return sveltekit_project


@pytest.mark.skipif(
    os.environ.get("SVELTEKIT_RUNTIME") != "1",
    reason="Enable with SVELTEKIT_RUNTIME=1",
)
def test_sveltekit_checks_validate_typed_route(sveltekit_app: Path) -> None:
    for name in ("typecheck", "lint-svelte"):
        res = _run(sveltekit_app, "just", name)
        assert res.returncode == 0, res.stdout + res.stderr
        assert SETUP_MESSAGE in res.stdout

    path = sveltekit_app / "tsconfig.json"
    cfg = json.loads(path.read_text(encoding="utf-8"))
    cfg["extends"] = "$app/tsconfig"
    cfg["compilerOptions"]["types"].append("$app/types")
    path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")

    (sveltekit_app / "vite.config.ts").write_text(
        "import { sveltekit } from '@sveltejs/kit/vite';\n"
        "import { defineConfig } from 'vite';\n"
        "export default defineConfig({ plugins: [sveltekit()] });\n",
        encoding="utf-8",
    )
    route = sveltekit_app / "src/routes"
    route.mkdir(parents=True)
    (sveltekit_app / "src/app.html").write_text(
        '<!doctype html>\n<html lang="en">\n'
        '<head><meta charset="utf-8">%sveltekit.head%</head>\n'
        "<body><div>%sveltekit.body%</div></body>\n</html>\n",
        encoding="utf-8",
    )
    (sveltekit_app / "src/app.d.ts").write_text(
        "declare global {}\n\nexport {};\n", encoding="utf-8"
    )
    (route / "+page.server.ts").write_text(
        "import type { PageServerLoad } from './$types';\n"
        "export const load = (() => ({ title: 'Hello' })) satisfies PageServerLoad;\n",
        encoding="utf-8",
    )
    page = route / "+page.svelte"
    src = (
        '<script lang="ts">\n'
        "  import type { PageProps } from './$types';\n"
        "  let { data }: PageProps = $props();\n"
        "</script>\n\n"
        "<h1>{data.title}</h1>\n"
    )
    page.write_text(src, encoding="utf-8")

    res = _run(sveltekit_app, "bunx", "--no-install", "vite", "build")
    assert res.returncode == 0, res.stdout + res.stderr
    assert "tsconfig_invalid" not in res.stdout + res.stderr
    assert (sveltekit_app / ".svelte-kit/output/server/index.js").is_file()

    res = _run(sveltekit_app, "just", "typecheck", "lint-svelte")
    assert res.returncode == 0, res.stdout + res.stderr
    assert res.stderr.count("bunx --no-install svelte-kit sync") == 1
    res = _run(sveltekit_app, "just", "format")
    assert res.returncode == 0, res.stdout + res.stderr
    for name in ("lint-ts", "knip", "depcruise"):
        shutil.rmtree(sveltekit_app / "node_modules/$app", ignore_errors=True)
        shutil.rmtree(sveltekit_app / ".svelte-kit", ignore_errors=True)
        res = _run(sveltekit_app, "just", name)
        assert res.returncode == 0, res.stdout + res.stderr

    file = sveltekit_app / "src/lib/Unused.svelte"
    file.parent.mkdir(exist_ok=True)
    file.write_text("<p>Unused</p>\n", encoding="utf-8")
    res = _run(sveltekit_app, "just", "knip")
    assert res.returncode != 0, res.stdout + res.stderr
    assert "Unused.svelte" in res.stdout + res.stderr
    file.unlink()

    typo = "tit" + "el"
    page.write_text(src.replace("data.title", f"data.{typo}"), encoding="utf-8")
    for name in ("typecheck", "lint-svelte"):
        res = _run(sveltekit_app, "just", name)
        assert res.returncode != 0
        assert typo in res.stdout + res.stderr

    page.write_text(
        src.replace(
            "</script>", "  let label = $derived(data.title);\n</script>"
        ).replace("{data.title}", "{@html label}"),
        encoding="utf-8",
    )
    res = _run(sveltekit_app, "just", "lint-svelte")
    assert res.returncode != 0
    assert "svelte/no-at-html-tags" in res.stdout + res.stderr

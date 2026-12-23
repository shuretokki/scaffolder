"""Check Copier updates and package isolation for Effect backends."""

import json
import re
import shutil
from functools import partial
from pathlib import Path

from conftest import commit_all, git
from copier import run_copy, run_update
from yaml import safe_dump, safe_load


def test_effect_backend_update_with_sveltekit(
    tmp_path: Path, scratch_template: Path, answers: dict[str, object]
) -> None:
    """Check that opting in keeps SvelteKit files and root dependencies."""
    source = shutil.copytree(scratch_template, tmp_path / "template")
    project = tmp_path / "project"
    config = source / "copier.yml"
    latest = config.read_bytes()
    old = safe_load(latest)
    del old["integration_effect_backend"]
    config.write_text(safe_dump(old, sort_keys=False), encoding="utf-8")
    commit_all(source, "Simulate a release before Effect support")
    git(source, "tag", "v0.0.2")
    run_copy(
        str(source),
        project,
        data={**answers, "languages": ["typescript"], "framework": "sveltekit"},
        defaults=True,
        vcs_ref="v0.0.2",
    )
    copier = project / ".config/.copier.yml"
    saved = safe_load(copier.read_text(encoding="utf-8"))
    assert "integration_effect_backend" not in saved
    assert not (project / "backend").exists()
    root_files = {
        path: (project / path).read_bytes()
        for path in (
            "package.json",
            "tsconfig.json",
            "tsconfig.svelte.json",
            "bunfig.toml",
            ".config/lint/svelte-eslint.config.mjs",
            ".config/lint/knip.json",
            ".github/workflows/checks.yml",
        )
    }
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Record project answers from before Effect support")

    config.write_bytes(latest)
    commit_all(source, "Add optional Effect support")
    git(source, "tag", "v0.0.3")
    update = partial(
        run_update,
        answers_file=".config/.copier.yml",
        dst_path=project,
        defaults=True,
        overwrite=True,
        vcs_ref="v0.0.3",
    )
    update()
    saved = safe_load(copier.read_text(encoding="utf-8"))
    assert saved["integration_effect_backend"] is False
    assert not (project / "backend").exists()
    commit_all(project, "Apply default answers")

    update(data={"integration_effect_backend": True})
    saved = safe_load(copier.read_text(encoding="utf-8"))

    assert saved["integration_effect_backend"] is True
    assert saved["framework"] == "sveltekit"
    for path, buf in root_files.items():
        assert (project / path).read_bytes() == buf, path

    backend = project / "backend"
    pkg = json.loads((backend / "package.json").read_text(encoding="utf-8"))
    assert pkg["packageManager"] == "bun@1.3.13"
    assert pkg["dependencies"] == {
        "@effect/platform-bun": "4.2.1",
        "effect": "4.2.1",
    }
    assert pkg["devDependencies"]["typescript"] == "7.1.1-rc"
    cfg = json.loads((backend / "tsconfig.json").read_text(encoding="utf-8"))
    assert "extends" not in cfg
    assert (backend / "test/api.test.ts").is_file()
    assert not (backend / "bun.lock").exists()
    assert not list(project.rglob("*.rej"))

    prek = safe_load((project / ".config/prek.yaml").read_text(encoding="utf-8"))
    hooks = {hook["id"]: hook for repo in prek["repos"] for hook in repo["hooks"]}
    for hook in ("lint-ts", "typecheck"):
        assert re.search(hooks[hook]["exclude"], "backend/src/api.ts")
        assert not re.search(hooks[hook]["exclude"], "src/index.ts")

    lock = backend / "bun.lock"
    lock.write_text("{}\n", encoding="utf-8")
    reuse = project / "REUSE.toml"
    assert '"backend/bun.lock"' in reuse.read_text(encoding="utf-8")
    commit_all(project, "Record backend with a consumer lockfile")

    update(data={"integration_effect_backend": False})

    assert not (backend / "package.json").exists()
    assert lock.read_text(encoding="utf-8") == "{}\n"
    assert '"backend/bun.lock"' not in reuse.read_text(encoding="utf-8")
    assert not list(project.rglob("*.rej"))


def test_effect_backend_requires_typescript(
    tmp_path: Path, scratch_template: Path, answers: dict[str, object]
) -> None:
    """If a project omits TypeScript, check that Copier omits backend files."""
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "framework": "nuxt", "integration_effect_backend": True},
        defaults=True,
    )
    assert not (tmp_path / "backend").exists()
    text = (tmp_path / "justfile").read_text(encoding="utf-8")
    assert "backend/**" not in text

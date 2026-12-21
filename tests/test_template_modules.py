"""Render modules in isolation and verify updates to shared files."""

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import ROOT, TAG, commit_all, git
from copier import run_copy, run_update
from copier.errors import UnsafeTemplateError
from yaml import safe_load


MIGRATION_SPEC = importlib.util.spec_from_file_location(
    "migrate_answers", ROOT / "parts/migrate-split-options.py"
)
MIGRATION = importlib.util.module_from_spec(MIGRATION_SPEC)
MIGRATION_SPEC.loader.exec_module(MIGRATION)


NEXT_TAG = "v0.0.2"
MODULES = {
    path: safe_load(path.read_text(encoding="utf-8"))
    for path in sorted(ROOT.glob("parts/*/*/test.yml"))
}
OFF = {}
for case in MODULES.values():
    for key, value in case["answers"].items():
        if isinstance(value, list):
            OFF[key] = []
        elif value is True:
            OFF[key] = False


def answer_selected(selected: dict, key: str, value: object) -> bool:
    """Return whether selected answers include a module requirement."""
    actual = selected.get(key)
    if isinstance(value, list):
        return set(value).issubset(actual or [])
    return actual == value


def assert_module_output(project: Path, module: Path, enabled: bool) -> None:
    manifest = module.with_name("files.yml")
    if manifest.is_file():
        for path in safe_load(manifest.read_text(encoding="utf-8")):
            assert (project / path).is_file() is enabled, path
    for path, text in MODULES[module]["contains"].items():
        output = project / path
        texts = text if isinstance(text, list) else [text]
        present = output.is_file() and all(
            item in output.read_text(encoding="utf-8") for item in texts
        )
        assert present is enabled, (path, text)


@pytest.mark.parametrize("module", MODULES, ids=lambda path: path.parent.name)
def test_each_module_renders_alone(tmp_path, scratch_template, answers, module):
    selected = MODULES[module]["answers"]
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, **OFF, **selected},
        defaults=True,
    )
    for candidate in MODULES:
        enabled = all(
            answer_selected(selected, key, value)
            for key, value in MODULES[candidate]["answers"].items()
        )
        assert_module_output(tmp_path, candidate, enabled=enabled)


@pytest.mark.parametrize("enabled", [False, True], ids=["all-off", "all-on"])
def test_modules_render_together(tmp_path, scratch_template, answers, enabled):
    selected = dict(OFF)
    if enabled:
        for case in MODULES.values():
            for key, value in case["answers"].items():
                if isinstance(value, list):
                    selected[key] = list(dict.fromkeys(selected[key] + value))
                else:
                    selected[key] = value
    run_copy(
        str(scratch_template), tmp_path, data={**answers, **selected}, defaults=True
    )
    for module in MODULES:
        module_enabled = enabled and all(
            answer_selected(selected, key, value)
            for key, value in MODULES[module]["answers"].items()
        )
        assert_module_output(tmp_path, module, enabled=module_enabled)
    editorconfig = (tmp_path / ".editorconfig").read_text(encoding="utf-8")
    assert (
        editorconfig.splitlines()[:9]
        == (ROOT / ".editorconfig").read_text(encoding="utf-8").splitlines()
    )
    if enabled:
        packages = (tmp_path / "nix/packages.nix").read_text(encoding="utf-8")
        assert packages.splitlines().count("  pkgs.bun") == 1
        assert packages.splitlines().count("  pkgs.nodejs") == 1
        mise_config = (tmp_path / ".config/mise.toml").read_text(encoding="utf-8")
        assert 'bun = "1.3.13"' in mise_config
        assert '"pipx:semgrep" = "1.188.0"' in mise_config
        renovate = (tmp_path / ".github/renovate.json").read_text(encoding="utf-8")
        assert '"matchDepTypes": ["devDependencies"]' in renovate
    assert not (tmp_path / "parts").exists()
    saved = safe_load(
        (tmp_path / ".config" / ".copier.yml").read_text(encoding="utf-8")
    )
    assert "feature_modules" not in saved
    assert "feature_files" not in saved


def test_svelte_module_keeps_package_json_valid(tmp_path, scratch_template, answers):
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "languages": ["typescript"], "framework": "sveltekit"},
        defaults=True,
    )

    package = safe_load((tmp_path / "package.json").read_text(encoding="utf-8"))
    assert package["devDependencies"]["eslint-plugin-svelte"] == "3.24.1"


def test_stale_svelte_answer_without_typescript_is_ignored(
    tmp_path, scratch_template, answers
):
    run_copy(
        str(scratch_template),
        tmp_path,
        data={**answers, "languages": [], "framework": "sveltekit"},
        defaults=True,
    )
    svelte = next(path for path in MODULES if path.parent.name == "svelte")
    assert_module_output(tmp_path, svelte, enabled=False)


def test_legacy_svelte_answer_migrates(tmp_path):
    answers = tmp_path / "answers.yml"
    legacy_key = "integration_" + "svelte"
    answers.write_text(
        "languages: [typescript]\n" + f"{legacy_key}: true\n",
        encoding="utf-8",
    )

    MIGRATION.migrate_answers(answers)

    migrated = safe_load(answers.read_text(encoding="utf-8"))
    assert migrated["framework"] == "sveltekit"
    assert migrated["languages"] == ["typescript"]
    assert legacy_key not in migrated


def test_migration_script_accepts_answers_path_only(tmp_path):
    answers = tmp_path / "answers.yml"
    answers.write_text("languages: [nuxt]\n", encoding="utf-8")

    subprocess.run(
        [sys.executable, str(ROOT / "parts/migrate-split-options.py"), str(answers)],
        check=True,
    )

    migrated = safe_load(answers.read_text(encoding="utf-8"))
    assert migrated["framework"] == "nuxt"
    assert migrated["languages"] == []


def test_platform_fragment_update_preserves_downstream_flake(
    tmp_path, scratch_template, answers
):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    run_copy(
        str(source),
        project,
        data={**answers, "platforms": ["linux", "macos"]},
        defaults=True,
        vcs_ref=TAG,
    )

    flake = project / "flake.nix"
    old_system = '        "x86_64-darwin"\n'
    downstream = flake.read_text().replace(
        "      perSystem =", "      debug = true;\n      perSystem ="
    )
    assert old_system in downstream
    assert "      debug = true;" in downstream
    flake.write_text(downstream)
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Render the template and customize the flake")

    systems = source / "parts/platforms/macos/flake-systems.nix.jinja"
    systems.parent.mkdir(parents=True, exist_ok=True)
    systems.write_text('{% raw %}\n        "aarch64-darwin"\n{%- endraw -%}\n')
    commit_all(source, "Change the supported macOS systems")
    git(source, "tag", NEXT_TAG)

    run_update(
        answers_file=".config/.copier.yml",
        dst_path=project,
        defaults=True,
        overwrite=True,
    )

    assert flake.read_text() == downstream.replace(old_system, "")
    saved = safe_load((project / ".config" / ".copier.yml").read_text())
    assert saved["_src_path"] == str(source)
    assert saved["_commit"] == NEXT_TAG
    assert saved["platforms"] == ["linux", "macos"]
    assert not list(project.rglob("*.rej"))


def test_update_from_task_enabled_revision(tmp_path, scratch_template, answers):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    config = source / "copier.yml"
    task_free_config = config.read_bytes()
    config.write_bytes(
        task_free_config + b"\n_tasks: [copier-legacy-task-must-not-run]\n"
    )
    licenses = source / "template/LICENSES"
    shutil.rmtree(licenses)
    commit_all(source, "Simulate a task-enabled template revision")
    git(source, "tag", NEXT_TAG)

    project = tmp_path / "project"
    run_copy(
        str(source),
        project,
        data={**answers, "management_tools": True, "agent_setup": True},
        defaults=True,
        skip_tasks=True,
        vcs_ref=NEXT_TAG,
    )
    shutil.copytree(scratch_template / "template/LICENSES", project / "LICENSES")
    readme = project / "README.md"
    readme.write_bytes(readme.read_bytes() + b"\nDownstream content.\n")
    beads = project / ".beads"
    beads.mkdir()
    (beads / "issues.jsonl").write_text("Existing issue data\n")
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Customize the rendered project")

    config.write_bytes(task_free_config)
    shutil.copytree(scratch_template / "template/LICENSES", licenses)
    commit_all(source, "Ship licenses with the task-free template")
    latest_tag = "v0.0.3"
    git(source, "tag", latest_tag)

    with pytest.raises(UnsafeTemplateError):
        run_update(
            answers_file=".config/.copier.yml",
            dst_path=project,
            defaults=True,
            overwrite=True,
            vcs_ref=latest_tag,
        )
    run_update(
        answers_file=".config/.copier.yml",
        dst_path=project,
        defaults=True,
        overwrite=True,
        unsafe=True,
        skip_tasks=True,
        vcs_ref=latest_tag,
    )

    assert (
        safe_load((project / ".config" / ".copier.yml").read_text())["_commit"]
        == latest_tag
    )
    assert "Downstream content." in readme.read_text()
    assert (beads / "issues.jsonl").read_text() == "Existing issue data\n"
    for license_file in licenses.iterdir():
        assert (
            project / "LICENSES" / license_file.name
        ).read_bytes() == license_file.read_bytes()
    assert not list(project.rglob("*.rej"))

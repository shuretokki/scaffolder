import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from conftest import TAG, commit_all, git
from copier import run_copy, run_update
from yaml import safe_dump, safe_load


SPLIT_TAG = "v0.1.14"
SAMPLE_FILES = ("src/index.ts", "test/unit/parse-label.test.ts")


def saved_answers(project: Path) -> dict:
    return safe_load((project / ".config" / ".copier.yml").read_text(encoding="utf-8"))


@pytest.mark.parametrize(("module", "paths"), [
    ("e2e", (".config/test/playwright.config.ts", "test/e2e/smoke.spec.ts")),
    ("mutation", (".config/test/stryker.config.json",)),
])
@pytest.mark.parametrize("use_data_file", [False, True])
def test_legacy_typescript_keeps_split_module(
    tmp_path, scratch_template, answers, module, paths, use_data_file
):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    question = f"integration_{module}"
    config = source / "copier.yml"
    current = config.read_bytes()
    legacy = safe_load(current)
    legacy.pop("_migrations")
    legacy[question] = {"type": "bool", "when": False, "default": True}
    modules = legacy["feature_modules"]
    modules["default"] = modules["default"].replace("[", f'["integrations/{module}",', 1)
    config.write_text(safe_dump(legacy, sort_keys=False), encoding="utf-8")
    commit_all(source, "Make the split module part of the original template")
    old_tag = "v0.1.13"
    git(source, "tag", old_tag)

    run_copy(
        str(source), project, data={**answers, "languages": ["typescript"]},
        defaults=True, vcs_ref=old_tag,
    )
    assert question not in saved_answers(project)
    before = {name: (project / name).read_bytes() for name in (*paths, *SAMPLE_FILES)}
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Commit the original TypeScript project")

    config.write_bytes(current)
    commit_all(source, "Make the split module optional")
    git(source, "tag", SPLIT_TAG)
    args = [sys.executable, "-m", "copier", "update", "--answers-file", ".config/.copier.yml", "--defaults", "--trust"]
    if use_data_file:
        data_file = tmp_path / "answers.yml"
        data_file.write_text("agent_setup: true\n", encoding="utf-8")
        args.extend(["--data-file", str(data_file)])
    result = subprocess.run(args, cwd=project, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr

    updated = saved_answers(project)
    assert updated["_commit"] == SPLIT_TAG
    assert updated[question] is True
    assert updated["agent_setup"] is use_data_file
    assert all((project / name).read_bytes() == contents for name, contents in before.items())
    assert not git(project, "diff", "HEAD", "--diff-filter=D", "--name-only").strip()
    assert not list(project.rglob("*.rej"))


def test_new_typescript_defaults_survive_update(tmp_path, scratch_template, answers):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    run_copy(
        str(source), project, data={**answers, "languages": ["typescript"]},
        defaults=True, vcs_ref=TAG,
    )
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Commit the default TypeScript project")

    git(source, "commit", "--allow-empty", "-q", "-m", "Tag the split release")
    git(source, "tag", SPLIT_TAG)
    run_update(answers_file=".config/.copier.yml", dst_path=project, defaults=True, overwrite=True, unsafe=True)

    saved = saved_answers(project)
    assert saved["_commit"] == SPLIT_TAG
    assert saved["integration_e2e"] is False
    assert saved["integration_mutation"] is False
    assert saved["skip_typescript_sample"] is False
    assert all((project / path).is_file() for path in SAMPLE_FILES)
    package = (project / "package.json").read_text(encoding="utf-8")
    assert "@playwright/test" not in package
    assert "@stryker-mutator/core" not in package


@pytest.mark.parametrize("skip", [False, True])
def test_typescript_sample_answer_survives_update(
    tmp_path, scratch_template, answers, skip
):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    run_copy(
        str(source), project,
        data={**answers, "languages": ["typescript"], "skip_typescript_sample": skip,
              "integration_e2e": True},
        defaults=True, vcs_ref=TAG,
    )
    assert all((project / path).is_file() is not skip for path in SAMPLE_FILES)
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Commit the project with the selected sample option")

    starter = source / "parts/languages/typescript-sample/files/src/index.ts"
    starter.write_text(starter.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    commit_all(source, "Revise the starter source")
    next_tag = "v0.0.2"
    git(source, "tag", next_tag)
    run_update(answers_file=".config/.copier.yml", dst_path=project, defaults=True, overwrite=True, vcs_ref=next_tag)

    saved = saved_answers(project)
    assert saved["_commit"] == next_tag
    assert saved["skip_typescript_sample"] is skip
    assert saved["integration_e2e"] is True
    assert all((project / path).is_file() is not skip for path in SAMPLE_FILES)
    package = json.loads((project / "package.json").read_text(encoding="utf-8"))
    assert ("neverthrow" in package.get("dependencies", {})) is not skip
    assert ("zod" in package.get("dependencies", {})) is not skip
    assert ("fast-check" in package["devDependencies"]) is not skip
    smoke_test = (project / "test/e2e/smoke.spec.ts").read_text(encoding="utf-8")
    assert ("../../src/index" in smoke_test) is not skip

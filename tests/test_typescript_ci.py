"""Render the CI jobs for the selected languages and platforms."""

import pytest
from conftest import TAG
from copier import run_copy
from yaml import safe_load


@pytest.mark.parametrize("platforms", [["linux", "windows"], ["linux"]])
@pytest.mark.parametrize("languages", [["typescript"], []])
def test_typescript_ci(tmp_path, scratch_template, answers, platforms, languages):
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "platforms": platforms,
            "languages": languages,
            "management_tools": True,
        },
        defaults=True,
        vcs_ref=TAG,
    )
    workflow = tmp_path / ".github/workflows/checks.yml"
    jobs = safe_load(workflow.read_text(encoding="utf-8"))["jobs"]

    assert ("typescript" in jobs) == ("typescript" in languages)
    if "typescript" in jobs:
        linux = jobs["typescript"]
        assert linux["runs-on"] == "ubuntu-latest"
        commands = [step["run"] for step in linux["steps"] if "run" in step]
        install = "nix develop --command bun install --frozen-lockfile"
        assert commands.index(install) < commands.index("nix develop --command just check")

    assert ("windows" in jobs) == ("windows" in platforms)
    if "windows" in jobs:
        commands = [step["run"] for step in jobs["windows"]["steps"] if "run" in step]
        install = "bun install --frozen-lockfile"
        if "typescript" in languages:
            assert commands.index(install) < commands.index("just check")
        else:
            assert install not in commands

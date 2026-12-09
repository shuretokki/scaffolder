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
        assert linux["timeout-minutes"] == 20
        shared_checks = next(step for step in linux["steps"] if step.get("name") == "Run the shared checks")
        assert shared_checks["timeout-minutes"] == 15
        assert shared_checks["run"] == (
            "nix develop --command just --shell timeout "
            "--shell-arg=--verbose --shell-arg=--kill-after=5s --shell-arg=300s "
            "--shell-arg=bash --shell-arg=-euo --shell-arg=pipefail --shell-arg=-c "
            "check </dev/null"
        )
        commands = [step["run"] for step in linux["steps"] if "run" in step]
        install = "nix develop --command bun install --frozen-lockfile"
        assert commands.index(install) < commands.index(shared_checks["run"])

        justfile = (tmp_path / "justfile").read_text(encoding="utf-8")
        depcruise = justfile.split("\ndepcruise:\n", 1)[1].splitlines()[0].split()
        assert depcruise[:3] == ["bunx", "--no-install", "depcruise"]
        assert "--bun" not in depcruise
        packages = (tmp_path / "nix/packages.nix").read_text(encoding="utf-8")
        assert "pkgs.coreutils" in packages.split()

    assert ("windows" in jobs) == ("windows" in platforms)
    if "windows" in jobs:
        commands = [step["run"] for step in jobs["windows"]["steps"] if "run" in step]
        install = "bun install --frozen-lockfile"
        if "typescript" in languages:
            assert commands.index(install) < commands.index("just check")
        else:
            assert install not in commands

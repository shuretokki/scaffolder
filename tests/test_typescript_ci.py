"""Render the CI jobs for the selected languages and platforms."""

import pytest
from conftest import TAG
from copier import run_copy
from yaml import safe_load


@pytest.mark.parametrize("platforms", [["linux", "windows"], ["linux"]])
@pytest.mark.parametrize(
    ("framework", "languages"),
    [("none", ["typescript"]), ("nuxt", []), ("nuxt", ["typescript"]), ("none", [])],
)
def test_typescript_ci(
    tmp_path, scratch_template, answers, platforms, framework, languages
):
    run_copy(
        str(scratch_template),
        tmp_path,
        data={
            **answers,
            "platforms": platforms,
            "languages": languages,
            "framework": framework,
            "management_tools": True,
        },
        defaults=True,
        vcs_ref=TAG,
    )
    workflow = tmp_path / ".github/workflows/checks.yml"
    jobs = safe_load(workflow.read_text(encoding="utf-8"))["jobs"]
    mode = (
        "${{ (github.event_name == 'push' && github.ref == 'refs/heads/main' && 'full') "
        "|| inputs.mode || 'standard' }}"
    )

    nuxt = framework == "nuxt"
    assert ("typescript" in jobs) == ("typescript" in languages and not nuxt)
    assert ("nuxt" in jobs) == nuxt
    if languages:
        linux = jobs["nuxt" if nuxt else "typescript"]
        assert linux["runs-on"] == "ubuntu-latest"
        assert linux["timeout-minutes"] == 20
        shared_checks = next(
            step
            for step in linux["steps"]
            if step.get("name") == "Run the shared checks"
        )
        assert shared_checks["timeout-minutes"] == 15
        assert shared_checks["env"]["CHECK_MODE"] == mode
        assert all(
            len(line) <= 120
            for line in workflow.read_text(encoding="utf-8").splitlines()
            if "github.event_name == 'push'" in line
        )
        assert shared_checks["run"] == (
            "nix develop --command just --shell timeout "
            "--shell-arg=--verbose --shell-arg=--kill-after=5s --shell-arg=300s "
            "--shell-arg=bash --shell-arg=-euo --shell-arg=pipefail --shell-arg=-c "
            'check "$CHECK_MODE" </dev/null'
        )
        commands = [step["run"] for step in linux["steps"] if "run" in step]
        install = "nix develop --command bun install --frozen-lockfile"
        assert commands.index(install) < commands.index(shared_checks["run"])
        if nuxt:
            guard = commands[0]
            assert "if [ ! -f package.json ]" in guard
            assert "exit 0" in guard
            install_step = next(
                step for step in linux["steps"] if step.get("run") == install
            )
            condition = "${{ hashFiles('package.json') != '' }}"
            assert install_step["if"] == shared_checks["if"] == condition
            assert all("--if-present" not in command for command in commands)

        justfile = (tmp_path / "justfile").read_text(encoding="utf-8")
        assert '[arg("mode", pattern="standard|full")]' in justfile
        assert 'check mode="standard":' in justfile
        assert 'if mode == "full"' in justfile
        depcruise = justfile.split("\ndepcruise:", 1)[1].splitlines()[1].split()
        if nuxt:
            assert '"bunx --no-install depcruise' in " ".join(depcruise)
        else:
            assert depcruise[:3] == ["bunx", "--no-install", "depcruise"]
        assert "--bun" not in depcruise
        packages = (tmp_path / "nix/packages.nix").read_text(encoding="utf-8")
        assert "pkgs.coreutils" in packages.split()

    assert ("windows" in jobs) == ("windows" in platforms)
    if "windows" in jobs:
        assert jobs["windows"]["env"]["CHECK_MODE"] == mode
        commands = [step["run"] for step in jobs["windows"]["steps"] if "run" in step]
        install = "bun install --frozen-lockfile"
        if nuxt:
            guarded = next(command for command in commands if install in command)
            assert "Test-Path -PathType Leaf package.json" in guarded
            assert commands.index(guarded) < commands.index(
                "just check $env:CHECK_MODE"
            )
        elif "typescript" in languages:
            assert commands.index(install) < commands.index(
                "just check $env:CHECK_MODE"
            )
        else:
            assert install not in commands

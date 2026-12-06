"""Every rendered project carries a justfile, and the mise recipe follows the Windows route."""

import shutil
import subprocess
import tomllib

import pytest
from copier import run_copy

from conftest import ROOT, TAG, git


@pytest.fixture
def just():
    executable = shutil.which("just")
    if not executable or not shutil.which("uv"):
        pytest.skip("just and uv are required to run rendered recipes")

    def run(project, *args, check=True):
        result = subprocess.run([executable, *args], cwd=project, capture_output=True, text=True)
        if check:
            assert result.returncode == 0, result.stdout + result.stderr
        return result

    return run


@pytest.fixture
def render(scratch_template, answers, tmp_path):
    def copy(**extra):
        project = tmp_path / "project"
        run_copy(
            str(scratch_template),
            project,
            data={**answers, **extra},
            defaults=True,
            unsafe=True,
            skip_tasks=True,
            vcs_ref=TAG,
        )
        return project

    return copy


@pytest.mark.parametrize("management", [False, True])
def test_linux_only_has_justfile(render, management):
    """A Linux-only project holds justfile, and management.just only with the management tools."""
    project = render(platforms=["linux"], management_tools=management)
    justfile = (project / "justfile").read_text()
    assert "check:" in justfile
    assert (project / "management.just").exists() is management
    assert ("mod management" in justfile) is management
    reuse = (project / "REUSE.toml").read_text()
    assert '"justfile"' in reuse
    assert ('"management.just"' in reuse) is management
    if management:
        assert 'skills tools="agents,claude":' in (project / "management.just").read_text()
    assert '".config/mise.toml"' not in reuse
    assert not (project / ".config/mise.toml").exists()
    assert "drift" not in justfile
    assert ".config/mise.toml" not in justfile


def test_windows_keeps_drift(render):
    """A project with windows keeps mise.toml and the drift recipe."""
    project = render(platforms=["linux", "windows"])
    config = tomllib.loads((project / ".config/mise.toml").read_text())
    assert config["tools"]["aqua:PowerShell/PowerShell"] == "7.7.0"
    assert "drift:" in (project / "justfile").read_text()
    assert "winget install Microsoft.PowerShell" in (project / ".github/CONTRIBUTING.md").read_text()
    assert "  node_modules/\n" in (project / ".config/yamllint.yaml").read_text()


def test_devenv_always_installs_just(render):
    """The devenv file installs just and wires the check script for every platform choice."""
    project = render(platforms=["linux"])
    devenv = (project / "devenv.nix").read_text()
    assert "import ./nix/packages.nix pkgs" in devenv
    assert "pkgs.just" in (project / "nix/packages.nix").read_text()
    assert "scripts.check.exec" in devenv


RECIPE_ARGUMENTS = {
    **dict.fromkeys((
        "actionlint", "actions", "check", "clean", "doctor", "drift", "fmt-check", "hooks",
        "links", "lint", "pin", "pinact", "reuse", "typos", "yamllint", "zizmor",
        "management::bootstrap", "management::changes", "management::init", "management::ready",
        "management::skills", "management::sync", "agents::install", "agents::list", "agents::doctor",
    ), ()),
    "management::validate": ("example-change",),
    "agents::skill": ("example/repo", "example-skill"),
    "agents::mcp": ("example", "https://example.org/mcp"),
    "agents::mcp-remove": ("example",),
    "agents::remove": ("example",),
}


def test_recipe_parity(render, just):
    project = render(platforms=["linux", "windows"], management_tools=True, agent_setup=True)
    assert set(just(project, "--summary").stdout.split()) == RECIPE_ARGUMENTS.keys()
    listing = just(project, "--list", "--list-submodules").stdout
    for recipe, args in RECIPE_ARGUMENTS.items():
        assert f"    {recipe.split('::')[-1]}" in listing
        just(project, "--yes", "--dry-run", recipe, *args)
    just(project, "fmt-check")


@pytest.mark.parametrize("platforms", [["linux"], ["linux", "windows"]])
@pytest.mark.parametrize(("languages", "language_dirs"), [
    ([], []),
    (["python"], [".venv", ".pytest_cache", ".ruff_cache"]),
    (["nuxt"], [".nuxt", ".output", "node_modules"]),
    (["python", "nuxt"], [".venv", ".pytest_cache", ".ruff_cache", ".nuxt", ".output", "node_modules"]),
])
def test_clean_follows_languages(render, just, platforms, languages, language_dirs):
    project = render(platforms=platforms, languages=languages)
    targets = [".devenv", ".direnv", *language_dirs]
    justfile = (project / "justfile").read_text()
    assert f'[confirm("Delete {" ".join(targets)}?")]' in justfile
    assert justfile.count("\nclean:") == 1
    assert "\n\n\n" not in justfile
    for target in targets:
        folder = project / target
        folder.mkdir()
        (folder / "cache").touch()
    just(project, "--yes", "clean")
    just(project, "--yes", "clean")
    assert all(not (project / target).exists() for target in targets)
    assert (project / "README.md").exists()


def test_hooks_preserves_existing_custom_hook(render, just):
    project = render(platforms=["linux", "windows"])
    git(project, "init", "-q")
    just(project, "hooks")
    hook = project / ".git/hooks/pre-commit"
    installed = b"#!/bin/sh\n# written by just hooks\nexec just lint actionlint\n"
    assert hook.read_bytes() == installed
    just(project, "hooks")
    assert hook.read_bytes() == installed
    custom = b"#!/bin/sh\nexit 0\n"
    hook.write_bytes(custom)
    refused = just(project, "hooks", check=False)
    assert refused.returncode != 0
    assert "was not written by just hooks" in refused.stderr
    assert hook.read_bytes() == custom


def test_drift_checks_installed_versions(render, just):
    project = render(platforms=["linux", "windows"])
    version = just(project, "--version").stdout.split()[1]
    major, minor, patch = map(int, version.split("."))
    config = project / ".config/mise.toml"
    config.write_text(f'[tools]\n"aqua:casey/just" = "{version}"\n', encoding="utf-8")
    assert just(project, "drift").stdout == ""
    config.write_text(
        f'[tools]\n"github:example/just-cli" = {{ version = "{major}.{minor}.{patch + 1}", bin = "just" }}\n',
        encoding="utf-8",
    )
    assert "warn: just is" in just(project, "drift").stdout
    config.write_text(f'[tools]\n"aqua:casey/just" = "{major}.{minor + 1}.0"\n', encoding="utf-8")
    drift = just(project, "drift", check=False)
    assert drift.returncode != 0
    assert "drift: just is" in drift.stdout


def test_reuse_lints_rendered_project(render, just):
    project = render(platforms=["linux", "windows"])
    shutil.copytree(ROOT / "LICENSES", project / "LICENSES")
    just(project, "reuse")

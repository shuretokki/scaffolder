"""Every rendered project carries a justfile, and the mise recipe follows the Windows route."""

import shutil
import subprocess

import pytest


def render(copie, scratch_template, answers, **extra):
    """Render the scratch template with changed answers and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, **extra},
        template_dir=scratch_template,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


@pytest.mark.parametrize("management", [False, True])
def test_linux_only_has_justfile(copie, scratch_template, answers, management):
    """A Linux-only project holds justfile, and management.just only with the management tools."""
    project = render(copie, scratch_template, answers, platforms=["linux"], management_tools=management)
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


def test_windows_keeps_drift(copie, scratch_template, answers):
    """A project with windows keeps mise.toml and the drift recipe."""
    project = render(copie, scratch_template, answers, platforms=["linux", "windows"])
    assert (project / ".config/mise.toml").exists()
    assert "drift:" in (project / "justfile").read_text()


def test_devenv_always_installs_just(copie, scratch_template, answers):
    """The devenv file installs just and wires the check script for every platform choice."""
    project = render(copie, scratch_template, answers, platforms=["linux"])
    devenv = (project / "devenv.nix").read_text()
    assert "pkgs.just" in devenv
    assert "scripts.check.exec" in devenv


CLEAN_CASES = [
    (["linux"], [], ".devenv .direnv", None),
    (["linux", "windows"], [], ".devenv .direnv", None),
    (["linux"], ["python"], ".devenv .direnv .venv .pytest_cache .ruff_cache", ".venv, .pytest_cache, .ruff_cache"),
    (["linux", "windows"], ["nuxt"], ".devenv .direnv .nuxt .output node_modules", ".nuxt, .output, node_modules"),
    (["linux", "windows"], ["python", "nuxt"],
     ".devenv .direnv .venv .pytest_cache .ruff_cache .nuxt .output node_modules",
     ".venv, .pytest_cache, .ruff_cache, .nuxt, .output, node_modules"),
]


@pytest.mark.parametrize(("platforms", "languages", "unix_dirs", "windows_dirs"), CLEAN_CASES)
def test_clean_follows_platform_and_languages(copie, scratch_template, answers, platforms, languages, unix_dirs, windows_dirs):
    """The unix clean names the devenv and language folders, and a windows clean exists only with a language."""
    project = render(copie, scratch_template, answers, platforms=platforms, languages=languages)
    justfile = (project / "justfile").read_text()
    assert f"rm -rf {unix_dirs}" in justfile
    assert f'[confirm("Delete {unix_dirs}?")]' in justfile
    assert justfile.count("\nclean:") == (1 if windows_dirs is None else 2)
    if windows_dirs:
        assert f"Remove-Item -Recurse -Force -ErrorAction SilentlyContinue {windows_dirs}" in justfile
    assert "\n\n\n" not in justfile
    if shutil.which("just"):
        run = subprocess.run(
            ["just", "--unstable", "--fmt", "--check"], cwd=project, capture_output=True, text=True, check=False,
        )
        assert run.returncode == 0, run.stdout + run.stderr

"""Rendered projects get the agent setup only when the answer is on."""

import shutil
import subprocess

import pytest


def render(copie, scratch_template, answers, agent_setup):
    """Render the scratch template with the given answer and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "agent_setup": agent_setup},
        template_dir=scratch_template,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


@pytest.mark.parametrize("agent_setup", [False, True])
def test_files_follow_the_answer(copie, scratch_template, answers, agent_setup):
    """The module, the manifest, the package and the licence paths appear only with the answer."""
    project = render(copie, scratch_template, answers, agent_setup)
    assert (project / ".config/just/agents.just").exists() is agent_setup
    assert not (project / "agents.just").exists()
    assert (project / "agents.toml").exists() is agent_setup
    assert ("mod agents '.config/just/agents.just'" in (project / "justfile").read_text()) is agent_setup
    assert ("pkgs.dotagents" in (project / "nix/packages.nix").read_text()) is agent_setup
    assert ('"agents.toml"' in (project / "REUSE.toml").read_text()) is agent_setup
    assert ("just agents install" in (project / ".github/CONTRIBUTING.md").read_text()) is agent_setup


@pytest.mark.skipif(shutil.which("just") is None, reason="just is not installed")
def test_recipes_are_listed_and_formatted(copie, scratch_template, answers):
    """The agents module lists every recipe and passes the just formatter."""
    project = render(copie, scratch_template, answers, True)
    listing = subprocess.run(
        ["just", "--unstable", "--list", "agents"], cwd=project, capture_output=True, text=True, check=False
    )
    assert listing.returncode == 0, listing.stderr
    for recipe in ("install", "list", "skill", "mcp", "mcp-remove", "remove", "doctor"):
        assert recipe in listing.stdout, recipe
    fmt = subprocess.run(
        ["just", "--unstable", "--fmt", "--check", "--justfile", ".config/just/agents.just"],
        cwd=project, capture_output=True, text=True, check=False,
    )
    assert fmt.returncode == 0, fmt.stdout + fmt.stderr


@pytest.mark.parametrize("agent_setup", [False, True])
def test_linters_skip_installed_skills(copie, scratch_template, answers, agent_setup):
    """Skill files that dotagents installs stay out of the yaml and spelling checks."""
    project = render(copie, scratch_template, answers, agent_setup)
    assert (".agents/" in (project / ".config/yamllint.yaml").read_text()) is agent_setup
    assert (".agents/" in (project / ".config/typos.toml").read_text()) is agent_setup

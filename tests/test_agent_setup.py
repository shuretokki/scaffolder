"""Rendered projects get the agent setup only when the answer is on."""

import shutil
import subprocess

import pytest
from conftest import git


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
    """Render the module and package when selected, then leave initialization to the owner."""
    project = render(copie, scratch_template, answers, agent_setup)
    assert (project / ".config/just/agents.just").exists() is agent_setup
    assert not (project / "agents.just").exists()
    assert not (project / "agents.toml").exists()
    assert ("mod agents '.config/just/agents.just'" in (project / "justfile").read_text()) is agent_setup
    assert ("pkgs.dotagents" in (project / "nix/packages.nix").read_text()) is agent_setup
    assert ('"agents.toml"' in (project / "REUSE.toml").read_text()) is agent_setup
    guide = (project / ".github/CONTRIBUTING.md").read_text()
    assert "After rendering a new project" not in guide
    assert "just agents init" not in guide
    assert ("just agents install" in guide) is agent_setup


@pytest.mark.parametrize("agent_setup", [False, True])
def test_windows_pins_dotagents_in_mise(copie, scratch_template, answers, agent_setup):
    """Pin dotagents in mise for Windows when the agent setup is on."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux", "windows"], "agent_setup": agent_setup},
        template_dir=scratch_template,
    )
    assert result.exit_code == 0, result.exception
    mise = (result.project_dir / ".config/mise.toml").read_text()
    assert ('"npm:@sentry/dotagents" = "3.5.0"' in mise) is agent_setup


@pytest.mark.skipif(shutil.which("just") is None, reason="just is not installed")
def test_recipes_are_listed_and_formatted(copie, scratch_template, answers):
    """The agents module lists every recipe and passes the just formatter."""
    project = render(copie, scratch_template, answers, True)
    listing = subprocess.run(
        ["just", "--unstable", "--list", "agents"], cwd=project, capture_output=True, text=True, check=False
    )
    assert listing.returncode == 0, listing.stderr
    for recipe in ("init", "install", "list", "skill", "mcp", "mcp-remove", "remove", "doctor"):
        assert recipe in listing.stdout, recipe
    fmt = subprocess.run(
        ["just", "--unstable", "--fmt", "--check", "--justfile", ".config/just/agents.just"],
        cwd=project, capture_output=True, text=True, check=False,
    )
    assert fmt.returncode == 0, fmt.stdout + fmt.stderr


@pytest.mark.skipif(
    not all(shutil.which(tool) for tool in ("just", "dotagents")),
    reason="just and dotagents are required to initialize agent setup",
)
def test_init_creates_manifest(copie, scratch_template, answers):
    project = render(copie, scratch_template, answers, True)
    git(project, "init", "-q", "-b", "main")
    subprocess.run(["just", "agents", "init"], cwd=project, check=True)
    assert (project / "agents.toml").is_file()


@pytest.mark.parametrize("agent_setup", [False, True])
def test_linters_skip_installed_skills(copie, scratch_template, answers, agent_setup):
    """Skill files that dotagents installs stay out of the yaml and spelling checks."""
    project = render(copie, scratch_template, answers, agent_setup)
    assert (".agents/" in (project / ".config/text/yamllint.yaml").read_text()) is agent_setup
    assert (".agents/" in (project / ".config/text/typos.toml").read_text()) is agent_setup

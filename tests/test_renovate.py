"""The renovate question adds its files when on and nothing when off."""

from conftest import TAG


def render(copie, scratch_template, answers, renovate):
    """Render the template with the given renovate answer and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": [], "renovate": renovate},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


def test_render_with_renovate(copie, scratch_template, answers):
    """A project with the answer on gets the config and the workflow."""
    project = render(copie, scratch_template, answers, True)
    assert "config:recommended" in (project / ".github/renovate.json").read_text()
    assert not (project / "renovate.json").exists()
    workflow = (project / ".github/workflows/renovate.yml").read_text()
    assert "${{ vars.APP_CLIENT_ID }}" in workflow
    assert ".github/renovate.json" in (project / "REUSE.toml").read_text()


def test_render_without_renovate(copie, scratch_template, answers):
    """A project with the answer off gets neither file."""
    project = render(copie, scratch_template, answers, False)
    assert not (project / ".github/renovate.json").exists()
    assert not (project / ".github/workflows/renovate.yml").exists()
    assert ".github/renovate.json" not in (project / "REUSE.toml").read_text()

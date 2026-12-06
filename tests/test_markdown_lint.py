"""Rendered projects get the Markdown lint, and the OpenSpec ignores follow the management answer."""

from conftest import TAG


def render(copie, scratch_template, answers, management_tools):
    """Render the template with the given management answer and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": [], "management_tools": management_tools},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


def test_lint_with_management(copie, scratch_template, answers):
    """Projects with management tools get the lint job, the hook and the OpenSpec ignores."""
    project = render(copie, scratch_template, answers, True)
    assert "entry: rumdl check" in (project / ".config/prek.yaml").read_text()
    assert "rumdl check ." in (project / ".github/workflows/checks.yml").read_text()
    assert '"openspec/**"' in (project / ".config/rumdl.toml").read_text()


def test_lint_without_management(copie, scratch_template, answers):
    """Projects without management tools keep the lint and drop the OpenSpec ignores."""
    project = render(copie, scratch_template, answers, False)
    assert "entry: rumdl check" in (project / ".config/prek.yaml").read_text()
    assert "openspec" not in (project / ".config/rumdl.toml").read_text()

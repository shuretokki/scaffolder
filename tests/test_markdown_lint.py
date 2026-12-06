"""Rendered projects get Markdown lint with and without management tools."""

import pytest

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


@pytest.mark.parametrize("management_tools", [False, True])
def test_lint_with_and_without_management(copie, scratch_template, answers, management_tools):
    project = render(copie, scratch_template, answers, management_tools)
    assert "entry: rumdl check" in (project / ".config/prek.yaml").read_text()
    assert "rumdl check ." in (project / ".github/workflows/checks.yml").read_text()
    assert "openspec" not in (project / ".config/rumdl.toml").read_text()

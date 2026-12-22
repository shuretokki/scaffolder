"""The rendered agent guide follows the answers and names only commands and files that exist."""

import re
import subprocess

import pytest

FILE_TOKEN = re.compile(r"^(justfile|[\w./-]+\.(just|nix|toml|yml|md))$")
RECIPE_LINE = re.compile(r"^([a-z][\w-]*)\b[^\n]*:\s*(?:[^=\n]*)$", re.M)

COMBOS = [
    (["linux"], "none", [], False),
    (["linux"], "nuxt", [], True),
    (["linux", "windows"], "none", [], False),
    (["linux", "windows"], "nuxt", ["python"], True),
]


def render(
    copie, scratch_template, answers, platforms, framework, languages, management
):
    """Render the scratch template and return the project folder."""
    result = copie.copy(
        extra_answers={
            **answers,
            "platforms": platforms,
            "framework": framework,
            "languages": languages,
            "management_tools": management,
        },
        template_dir=scratch_template,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


def recipes(path):
    """Return the recipe names that a just file defines."""
    return set(RECIPE_LINE.findall(path.read_text()))


@pytest.mark.parametrize(("platforms", "framework", "languages", "management"), COMBOS)
def test_guide_matches_the_render(
    copie, scratch_template, answers, platforms, framework, languages, management
):
    """Each named recipe and file exists, and sections follow the answers."""
    project = render(
        copie, scratch_template, answers, platforms, framework, languages, management
    )
    guide = (project / "AGENTS.md").read_text()
    contributing = (project / ".github" / "CONTRIBUTING.md").read_text()

    assert "[contributor guide](.github/CONTRIBUTING.md)" in guide
    assert len(guide.splitlines()) <= (12 if management else 8)
    assert ("docs/spec/" in guide) is management
    assert ("`pm` Just module" in guide) is management
    assert "just check" in contributing
    assert "fix/broken-link" in contributing
    assert "nix develop" in contributing
    assert ("mise.toml" in contributing) is ("windows" in platforms)
    assert ("### Management" in contributing) is management
    assert ("bun add" in contributing) is (framework == "nuxt")
    assert ("### Windows" in contributing) is ("windows" in platforms)
    assert ("### Nuxt" in contributing) is (framework == "nuxt")
    assert "\n\n\n" not in contributing

    main = recipes(project / "justfile")
    sub = recipes(project / ".config/just/pm.just") if management else set()
    for command in re.findall(r"`just ([a-z][\w -]*?)(?: <\w+>)?`", contributing):
        words = command.split()
        if words[0] == "pm":
            assert words[1] in sub, command
        else:
            assert words[0] in main, command

    for token in re.findall(r"`([^`\s]+)`", guide + contributing):
        if FILE_TOKEN.match(token) and token != ".config/.copier.yml":
            assert (project / token).exists(), token


@pytest.mark.parametrize(("platforms", "framework", "languages", "management"), COMBOS)
def test_guide_passes_markdown_lint(
    copie, scratch_template, answers, platforms, framework, languages, management
):
    """Both files pass rumdl with the project's own config and end with one newline."""
    project = render(
        copie, scratch_template, answers, platforms, framework, languages, management
    )
    for name in ("AGENTS.md", ".github/CONTRIBUTING.md"):
        assert (project / name).read_text().endswith("\n"), name
    run = subprocess.run(
        ["rumdl", "check", "AGENTS.md", ".github/CONTRIBUTING.md"],
        cwd=project,
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, run.stdout + run.stderr


@pytest.mark.parametrize(("platforms", "framework", "languages", "management"), COMBOS)
def test_guide_stays_pushable(
    copie, scratch_template, answers, platforms, framework, languages, management
):
    """The guide and the contributing file hold no local path and no local file name."""
    project = render(
        copie, scratch_template, answers, platforms, framework, languages, management
    )
    for name in ("AGENTS.md", ".github/CONTRIBUTING.md"):
        text = (project / name).read_text()
        assert "/home/" not in text, name
        assert ".local." not in text, name

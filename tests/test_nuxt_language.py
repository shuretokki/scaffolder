"""The nuxt language adds its parts when chosen and nothing when it is absent."""

from conftest import TAG, commit_all, git, update_project

NUXT_FILES = {
    ".copier-answers.yml",
    ".gitattributes",
    ".gitignore",
    ".github/workflows/checks.yml",
    ".config/typos.toml",
    ".config/yamllint.yaml",
    "nix/packages.nix",
    "AGENTS.md",
    "justfile",
    ".github/CONTRIBUTING.md",
}


def render(copie, scratch_template, answers, languages):
    """Render the template with the given languages and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": languages},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


def test_render_with_nuxt(copie, scratch_template, answers):
    """A Nuxt project gets the shell, the ignore lines, the exclusions and the guarded job."""
    project = render(copie, scratch_template, answers, ["nuxt"])
    packages = (project / "nix/packages.nix").read_text()
    assert "pkgs.bun" in packages
    assert "pkgs.nodejs" in packages
    assert "node_modules/" in (project / ".gitignore").read_text()
    assert "*.vue" in (project / ".gitattributes").read_text()
    assert ".nuxt/" in (project / ".config/typos.toml").read_text()
    assert ".nuxt/" in (project / ".config/yamllint.yaml").read_text()
    workflow = (project / ".github/workflows/checks.yml").read_text()
    assert "  nuxt:" in workflow
    assert "--exclude-path node_modules" in workflow
    assert "package.json" in workflow


def test_render_without_nuxt(copie, scratch_template, answers):
    """A project without nuxt carries no trace of it."""
    project = render(copie, scratch_template, answers, [])
    for name in NUXT_FILES - {".copier-answers.yml"}:
        text = (project / name).read_text()
        assert "pkgs.bun" not in text, name
        assert "pkgs.nodejs" not in text, name
        assert "bun install" not in text, name
        assert "nuxt" not in text.lower(), name
        assert ("node_modules" in text) is (name == ".config/yamllint.yaml"), name


def test_add_nuxt(copie, scratch_template, answers):
    """A project gains nuxt through an update and changes only the files that nuxt touches."""
    project = render(copie, scratch_template, answers, [])
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "chore: render the template")

    saved = update_project(
        project, {**answers, "platforms": ["linux"], "languages": ["nuxt"]}
    )
    assert saved["languages"] == ["nuxt"]

    git(project, "add", "-A")
    changed = set(git(project, "diff", "--cached", "--name-only").split())
    assert changed <= NUXT_FILES, changed

"""The release question adds the Knope files when on and nothing when off."""

from conftest import TAG

FILES = (
    "knope.toml",
    "version.txt",
    ".github/workflows/prepare-release.yml",
    ".github/workflows/release.yml",
)


def render(copie, scratch_template, answers, release):
    """Render the template with the given release answer and return the project folder."""
    extra = {**answers, "platforms": ["linux"], "languages": [], "release": release}
    if release:
        extra["github_repo"] = "acme/widget"
    result = copie.copy(extra_answers=extra, template_dir=scratch_template, vcs_ref=TAG)
    assert result.exit_code == 0, result.exception
    return result.project_dir


def test_render_with_release(copie, scratch_template, answers):
    """A project with the answer on gets the config, the version file and both workflows."""
    project = render(copie, scratch_template, answers, True)
    for name in FILES:
        assert (project / name).exists(), name
    knope = (project / "knope.toml").read_text()
    assert 'owner = "acme"' in knope
    assert 'repo = "widget"' in knope
    assert "${{ vars.APP_CLIENT_ID }}" in (project / ".github/workflows/release.yml").read_text()
    reuse = (project / "REUSE.toml").read_text()
    assert '"knope.toml"' in reuse
    assert '"version.txt"' in reuse
    assert "pkgs.knope" in (project / "nix/packages.nix").read_text()


def test_render_without_release(copie, scratch_template, answers):
    """A project with the answer off gets none of those files."""
    project = render(copie, scratch_template, answers, False)
    for name in FILES:
        assert not (project / name).exists(), name
    assert "knope" not in (project / "REUSE.toml").read_text()
    assert "knope" not in (project / "nix/packages.nix").read_text()

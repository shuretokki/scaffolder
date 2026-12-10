"""The release question adds the Knope files when on and nothing when off."""

from pathlib import Path

from pytest_copie.plugin import Copie
from yaml import safe_load

from conftest import ROOT, TAG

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


def test_prepare_release_uses_temporary_push_credentials(
    copie: Copie, scratch_template: Path, answers: dict[str, object]
) -> None:
    project = render(copie, scratch_template, answers, True)
    workflow_path = ".github/workflows/prepare-release.yml"
    for root in (ROOT, project):
        workflow = (root / workflow_path).read_text(encoding="utf-8")
        assert "git remote set-url" not in workflow
        steps = safe_load(workflow)["jobs"]["prepare-release"]["steps"]
        checkout = next(
            step for step in steps
            if step.get("uses", "").startswith("actions/checkout@")
        )
        assert checkout["with"]["persist-credentials"] is False
        prepare = next(
            step for step in steps
            if "knope prepare-release" in step.get("run", "")
        )
        assert prepare["env"]["GITHUB_TOKEN"] == (
            "${{ steps.app-token.outputs.token }}"
        )
        commands = prepare["run"]
        assert "git remote get-url --push origin" in commands
        assert "GIT_CONFIG_COUNT=1" in commands
        assert 'GIT_CONFIG_KEY_0="http.$push_url.extraheader"' in commands
        assert (
            'GIT_CONFIG_VALUE_0="AUTHORIZATION: basic $push_auth"'
            in commands
        )


def test_render_without_release(copie, scratch_template, answers):
    """A project with the answer off gets none of those files."""
    project = render(copie, scratch_template, answers, False)
    for name in FILES:
        assert not (project / name).exists(), name
    assert "knope" not in (project / "REUSE.toml").read_text()
    assert "knope" not in (project / "nix/packages.nix").read_text()

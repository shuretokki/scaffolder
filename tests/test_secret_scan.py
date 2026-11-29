"""Rendered projects get the secret scan with the tool, the hook, the config and the job."""

from conftest import TAG


def test_render_has_secret_scan(copie, scratch_template, answers):
    """A rendered project holds the gitleaks tool, hook, config and CI job."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": []},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    project = result.project_dir
    devenv = (project / "devenv.nix").read_text()
    assert "pkgs.gitleaks" in devenv
    assert "gitleaks.enable = true" in devenv
    assert "useDefault = true" in (project / ".gitleaks.toml").read_text()
    workflow = (project / ".github/workflows/checks.yml").read_text()
    assert "gitleaks git --redact" in workflow
    assert "fetch-depth: 0" in workflow

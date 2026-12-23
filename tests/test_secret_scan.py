"""Rendered projects get the secret scan with the tool, the hook, the config and the job."""

from conftest import TAG
from yaml import safe_load


def test_render_has_secret_scan(copie, scratch_template, answers):
    """A rendered project holds the gitleaks tool, hook, config and CI job."""
    result = copie.copy(
        extra_answers={**answers, "platforms": ["linux"], "languages": []},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    project = result.project_dir
    assert "pkgs.gitleaks" in (project / "nix/packages.nix").read_text()
    hooks = safe_load((project / ".config/prek.yaml").read_text())["repos"][0]["hooks"]
    gitleaks = next(hook for hook in hooks if hook["id"] == "gitleaks")
    assert gitleaks["entry"] == "gitleaks git --config .config/security/gitleaks.toml --pre-commit --redact --staged --verbose"
    assert gitleaks["pass_filenames"] is False
    assert "useDefault = true" in (project / ".config/security/gitleaks.toml").read_text()
    workflow = (project / ".github/workflows/checks.yml").read_text()
    assert "gitleaks git --config .config/security/gitleaks.toml --redact" in workflow
    assert "fetch-depth: 0" in workflow

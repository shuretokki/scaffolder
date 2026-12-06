import pytest

from conftest import TAG


@pytest.mark.parametrize("contact", ["security@example.org", "https://example.org/contact"])
def test_security_policy_renders_the_private_contact(copie, scratch_template, answers, contact):
    result = copie.copy(
        extra_answers={**answers, "conduct_contact": contact},
        template_dir=scratch_template,
        vcs_ref=TAG,
    )
    assert result.exit_code == 0, result.exception
    policy = (result.project_dir / ".github/SECURITY.md").read_text(encoding="utf-8")
    assert "**Security and quality**" in policy
    assert f"send your report privately to **{contact}**" in policy

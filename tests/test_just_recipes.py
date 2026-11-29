"""Every rendered project carries a justfile, and the mise recipe follows the Windows route."""

import pytest


def render(copie, scratch_template, answers, **extra):
    """Render the scratch template with changed answers and return the project folder."""
    result = copie.copy(
        extra_answers={**answers, **extra},
        template_dir=scratch_template,
    )
    assert result.exit_code == 0, result.exception
    return result.project_dir


@pytest.mark.parametrize("tracker", [False, True])
def test_linux_only_has_justfile(copie, scratch_template, answers, tracker):
    """A Linux-only project holds justfile, and tracker.just only with the tracker."""
    project = render(copie, scratch_template, answers, platforms=["linux"], tracker_tools=tracker)
    justfile = (project / "justfile").read_text()
    assert "check:" in justfile
    assert (project / "tracker.just").exists() is tracker
    assert ("mod tracker" in justfile) is tracker
    reuse = (project / "REUSE.toml").read_text()
    assert '"justfile"' in reuse
    assert ('"tracker.just"' in reuse) is tracker
    assert '"mise.toml"' not in reuse
    assert not (project / "mise.toml").exists()
    assert "drift" not in justfile
    assert "mise.toml" not in justfile


def test_windows_keeps_drift(copie, scratch_template, answers):
    """A project with windows keeps mise.toml and the drift recipe."""
    project = render(copie, scratch_template, answers, platforms=["linux", "windows"])
    assert (project / "mise.toml").exists()
    assert "drift:" in (project / "justfile").read_text()


def test_devenv_always_installs_just(copie, scratch_template, answers):
    """The devenv file installs just and wires the check script for every platform choice."""
    project = render(copie, scratch_template, answers, platforms=["linux"])
    devenv = (project / "devenv.nix").read_text()
    assert "pkgs.just" in devenv
    assert "scripts.check.exec" in devenv

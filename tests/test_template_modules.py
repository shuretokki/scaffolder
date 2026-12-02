"""Updates to a platform fragment preserve downstream changes to its shared file."""

import shutil

from conftest import TAG, commit_all, git
from copier import run_copy, run_update
from yaml import safe_load


NEXT_TAG = "v0.0.2"


def test_platform_fragment_update_preserves_downstream_flake(
    tmp_path, scratch_template, answers
):
    source = shutil.copytree(scratch_template, tmp_path / "source")
    project = tmp_path / "project"
    run_copy(
        str(source),
        project,
        data={**answers, "platforms": ["linux", "macos"]},
        defaults=True,
        unsafe=True,
        skip_tasks=True,
        vcs_ref=TAG,
    )

    flake = project / "flake.nix"
    old_system = '        "x86_64-darwin"\n'
    downstream = flake.read_text().replace(
        "      perSystem =", "      debug = true;\n      perSystem ="
    )
    assert old_system in downstream
    assert "      debug = true;" in downstream
    flake.write_text(downstream)
    git(project, "init", "-q", "-b", "main")
    commit_all(project, "Render the template and customize the flake")

    systems = source / "parts/platforms/macos/flake-systems.nix.jinja"
    systems.parent.mkdir(parents=True, exist_ok=True)
    systems.write_text('{% raw %}\n        "aarch64-darwin"\n{%- endraw -%}\n')
    commit_all(source, "Change the supported macOS systems")
    git(source, "tag", NEXT_TAG)

    run_update(
        dst_path=project,
        defaults=True,
        overwrite=True,
        unsafe=True,
        skip_tasks=True,
    )

    assert flake.read_text() == downstream.replace(old_system, "")
    saved = safe_load((project / ".copier-answers.yml").read_text())
    assert saved["_src_path"] == str(source)
    assert saved["_commit"] == NEXT_TAG
    assert saved["platforms"] == ["linux", "macos"]
    assert not list(project.rglob("*.rej"))

"""Run Copier setup and update with real tools inside rootless Podman."""

import os
import shutil
import subprocess

import pytest
from conftest import GIT_ENV, ROOT, TAG, TEMPLATE_FILES, commit_all, git
from yaml import safe_load

pytestmark = pytest.mark.skipif(
    os.environ.get("TEST_CONTAINER_SETUP") != "1",
    reason="Set TEST_CONTAINER_SETUP=1 to run the networked Podman smoke test.",
)


NEXT_TAG = "v0.0.2"


def run_in_container(source, output, workdir, *command):
    subprocess.run(
        [
            "podman", "run", "--rm", "--userns=host",
            "--env", "NIX_CONFIG=sandbox = false",
            "--env", "DEVENV_TUI=false",
            *(arg for key, value in GIT_ENV.items() for arg in ("--env", f"{key}={value}")),
            "--mount", f"type=bind,source={source},target={source},readonly",
            "--mount", f"type=bind,source={output},target={workdir}",
            "--workdir", workdir, "docker.io/nixos/nix:2.28.5",
            "nix", "--extra-experimental-features", "nix-command flakes", "develop",
            "--accept-flake-config", "--no-write-lock-file", f"path:{source}#copier-setup",
            "--command", *command,
        ],
        check=True,
    )


def test_copy_and_update_in_rootless_podman(tmp_path, answers):
    rootless = subprocess.check_output(
        ["podman", "info", "--format", "{{.Host.Security.Rootless}}"], text=True
    )
    assert rootless.strip() == "true"
    source = tmp_path / "scaffolder"
    source.mkdir()
    for name in [*TEMPLATE_FILES, "flake.nix", "flake.lock", "nix"]:
        item = ROOT / name
        if item.is_dir():
            shutil.copytree(item, source / name)
        else:
            shutil.copy2(item, source / name)
    git(source, "init", "-q", "-b", "main")
    commit_all(source, "test(template): snapshot the setup fixture")
    git(source, "tag", TAG)
    with (source / "template/REUSE.toml.jinja").open("a") as reuse:
        reuse.write(
            '\n\n[[annotations]]\npath = ["license-probe.txt"]\n'
            'SPDX-FileCopyrightText = "Test Owner"\nSPDX-License-Identifier = "0BSD"\n'
        )
    (source / "template/license-probe.txt").write_text("Verify update-time license download.\n")
    commit_all(source, "test(template): require a new license on update")
    git(source, "tag", NEXT_TAG)

    output = tmp_path / "output"
    output.mkdir()
    required = [
        f"{key}={value}" for key, value in answers.items() if key not in {"project_name", "management_tools"}
    ]
    run_in_container(
        source, output, "/output", "sh", "-eu", "-c",
        r'''
        template=$1
        old_tag=$2
        shift 2
        copier copy --trust --defaults --vcs-ref="$old_tag" "$@" \
          -d project_name=default "$template" default
        copier copy --trust --defaults --vcs-ref="$old_tag" "$@" -d project_name=optional \
          -d docker_development=true -d agent_setup=true -d renovate=true -d release=true \
          -d github_repo=example/optional "$template" optional
        ''',
        "sh", str(source), TAG, *(arg for value in required for arg in ("-d", value)),
    )

    for name in ("default", "optional"):
        project = output / name
        saved = safe_load((project / ".copier-answers.yml").read_text())
        assert saved["_src_path"] == str(source)
        assert saved["_commit"] == TAG
        assert saved["management_tools"] is True
        assert saved["docker_development"] is (name == "optional")
        assert (project / "LICENSES/MIT.txt").stat().st_size > 0
        assert (project / ".beads/metadata.json").is_file()
        assert (project / ".beads/embeddeddolt").is_dir()
        assert (project / "openspec/config.yaml").is_file()
        assert not (project / "okf.toml").exists()
        assert (project / "agents.toml").exists() is (name == "optional")
        assert (project / "nix/packages.nix").is_file()
        assert (project / "nix/image.nix").exists() is (name == "optional")
        assert (project / ".github/renovate.json").exists() is (name == "optional")
        assert (project / "knope.toml").exists() is (name == "optional")
        assert (project / "LICENSES/MIT.txt").stat().st_uid == os.getuid()

    updated = output / "default"
    assert not (updated / "flake.lock").exists()
    assert not (updated / "LICENSES/0BSD.txt").exists()
    readme = updated / "README.md"
    readme.write_text(readme.read_text() + "\nDownstream content.\n")
    if not (updated / ".git").is_dir():
        git(updated, "init", "-q", "-b", "main")
    commit_all(updated, "Customize the rendered project")
    run_in_container(
        source, updated, "/project",
        "copier", "update", "--trust", "--defaults", "-d", "docker_development=true",
    )
    saved = safe_load((updated / ".copier-answers.yml").read_text())
    assert saved["_src_path"] == str(source)
    assert saved["_commit"] == NEXT_TAG
    assert saved["docker_development"] is True
    assert (updated / "nix/image.nix").is_file()
    assert "Downstream content." in (updated / "README.md").read_text()
    license_file = updated / "LICENSES/0BSD.txt"
    assert license_file.stat().st_size > 0
    assert license_file.stat().st_uid == os.getuid()
    assert not list(updated.rglob("*.rej"))
    assert (updated / "flake.lock").read_bytes() == (output / "optional/flake.lock").read_bytes()

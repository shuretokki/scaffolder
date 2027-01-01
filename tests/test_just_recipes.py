"""Every rendered project carries a justfile, and the mise recipe follows the Windows route."""

import json
import shutil
import subprocess
import sys
import tomllib
from textwrap import dedent
from unittest.mock import Mock, call

import pytest
from copier import run_copy
from yaml import safe_load

from conftest import ROOT, TAG, git


@pytest.fixture
def just():
    executable = shutil.which("just")
    if not executable or not shutil.which("uv"):
        pytest.skip("just and uv are required to run rendered recipes")

    def run(project, *args, check=True):
        result = subprocess.run(
            [executable, *args], cwd=project, capture_output=True, encoding="utf-8"
        )
        if check:
            assert result.returncode == 0, result.stdout + result.stderr
        return result

    return run


@pytest.fixture
def render(scratch_template, answers, tmp_path):
    def copy(**extra):
        project = tmp_path / "project"
        run_copy(
            str(scratch_template),
            project,
            data={**answers, **extra},
            defaults=True,
            vcs_ref=TAG,
        )
        return project

    return copy


@pytest.mark.parametrize("management", [False, True])
def test_linux_only_has_justfile(render, management):
    """A Linux-only project has a justfile and loads pm only with management tools."""
    project = render(platforms=["linux"], management_tools=management)
    justfile = (project / "justfile").read_text()
    assert 'check mode="standard":' in justfile
    assert "lint: typos yamllint just-lsp just-shellcheck nix-lint" in justfile
    assert '{{ require("just-shellcheck") }} --version' in justfile
    assert '{{ require("shellcheck") }} --version' in justfile
    module = project / ".config/just/pm.just"
    assert module.exists() is management
    assert not (project / "management.just").exists()
    assert ("mod pm '.config/just/pm.just'" in justfile) is management
    reuse = (project / "REUSE.toml").read_text()
    assert '"justfile"' in reuse
    assert ('".config/just/pm.just"' in reuse) is management
    if management:
        assert (project / "docs/spec/ideas/README.md").is_file()
        assert not (project / "openspec").exists()
    assert '".config/mise.toml"' not in reuse
    assert not (project / ".config/mise.toml").exists()
    assert "drift" not in justfile
    assert ".config/mise.toml" not in justfile


def test_windows_keeps_drift(render):
    """A project with windows keeps mise.toml and the drift recipe."""
    project = render(platforms=["linux", "windows"])
    config = tomllib.loads((project / ".config/mise.toml").read_text())
    assert config["tools"]["aqua:PowerShell/PowerShell"] == "7.7.0"
    assert config["tools"]["github:terror/just-lsp"] == "0.13.1"
    assert config["tools"]["aqua:koalaman/shellcheck"] == "0.12.0"
    assert config["tools"]["github:gregoryraymond/just-shellcheck"] == "0.1.0"
    assert "drift:" in (project / "justfile").read_text()
    assert (
        "winget install Microsoft.PowerShell"
        in (project / ".github/CONTRIBUTING.md").read_text()
    )
    assert "  node_modules/\n" in (project / ".config/text/yamllint.yaml").read_text()


@pytest.mark.parametrize("platforms", [["linux"], ["windows"], ["linux", "windows"]])
def test_modules_use_root_windows_shell(render, platforms):
    project = render(platforms=platforms, management_tools=True, agent_setup=True)
    shell = '[windows]\nset shell := ["pwsh.exe", "-NoLogo", "-NoProfile", "-Command"]'
    assert shell in (project / "justfile").read_text()
    modules = sorted((project / ".config/just").glob("*.just"))
    assert {module.stem for module in modules} >= {"pm", "agents"}
    for module in modules:
        assert shell in module.read_text(), module


def test_pm_uses_one_source(render, just):
    source = ROOT / "template/.config/{% if management_tools %}just{% endif %}/pm.just"
    copies = {path for path in ROOT.rglob("pm.just*") if path.is_file()}
    assert copies == {source}
    assert (
        f"mod pm '{source.relative_to(ROOT).as_posix()}'"
        in (ROOT / "justfile").read_text()
    )

    project = render(
        management_tools=True,
        project_name="scaffolder",
        release=True,
        github_repo="shuretokki/scaffolder",
    )
    assert (project / ".config/just/pm.just").read_bytes() == source.read_bytes()
    assert just(ROOT, "--list", "pm").stdout == just(project, "--list", "pm").stdout


@pytest.mark.parametrize("management", [False, True])
def test_windows_ci_bootstraps_before_ready(render, management):
    project = render(platforms=["windows"], management_tools=management)
    workflow = safe_load((project / ".github/workflows/checks.yml").read_text())
    steps = workflow["jobs"]["windows"]["steps"]
    checkout = next(
        step for step in steps if step.get("uses", "").startswith("actions/checkout@")
    )
    assert checkout["with"]["persist-credentials"] is False
    step_names = [step.get("name") for step in steps]
    bootstrap_name = "Bootstrap the issue database"
    if management:
        bootstrap = step_names.index(bootstrap_name)
        assert steps[bootstrap]["run"].rstrip().endswith("just pm bootstrap")
        assert steps[bootstrap + 1]["run"] == "just pm ready"
    else:
        assert bootstrap_name not in step_names
        assert all(step.get("run") != "just pm ready" for step in steps)


@pytest.mark.parametrize("windows", [False, True])
@pytest.mark.parametrize("management", [False, True])
def test_contributing_documents_platform_and_clone_setup(render, windows, management):
    project = render(
        platforms=["windows" if windows else "linux"], management_tools=management
    )
    guide = (project / ".github/CONTRIBUTING.md").read_text()
    agents = (project / "AGENTS.md").read_text()
    assert ("Native Windows requires PowerShell 7" in guide) is windows
    assert ("run recipes through `mise exec -- just`" in guide) is windows
    assert "After rendering a new project" not in guide
    assert "just pm init" not in guide
    assert "OpenSpec" not in guide
    for text in (guide, agents):
        _, heading, setup = text.partition(" After cloning\n\n")
        assert bool(heading) is management
        if management:
            bootstrap, skills = setup.split("\n\n", 1)[0].splitlines()
            assert bootstrap.startswith("1. Run `just pm bootstrap`")
            assert skills.startswith("2. Run `just pm skills --harness claude`")
    if management:
        ready = "Run `just pm ready` to list ready issues."
        assert ready in guide
        assert guide.index("`just pm bootstrap`") < guide.index(ready)
    else:
        assert "`just pm bootstrap`" not in guide
        assert "`just pm ready`" not in guide


@pytest.mark.parametrize("platforms", [["linux"], ["linux", "macos", "windows"]])
def test_flake_always_installs_just_and_recipe_linters(render, platforms):
    project = render(platforms=platforms)
    flake = (project / "flake.nix").read_text()
    assert "devShells.default = pkgs.mkShell" in flake
    assert "import ./nix/packages.nix pkgs" in flake
    pkgs = (project / "nix/packages.nix").read_text().splitlines()
    assert "  pkgs.just" in pkgs
    assert "  pkgs.just-lsp" in pkgs
    assert "  (pkgs.callPackage ./pkgs/just-shellcheck.nix { })" in pkgs
    assert "  pkgs.shellcheck" in pkgs
    assert "  pkgs.nixfmt" in pkgs
    assert "  pkgs.statix" in pkgs
    assert "  pkgs.deadnix" in pkgs
    assert (project / "nix/pkgs/just-shellcheck.nix").is_file()
    assert "use flake" in (project / ".envrc").read_text().splitlines()
    assert not list(project.glob("devenv.*"))


RECIPE_ARGUMENTS = {
    **dict.fromkeys(
        (
            "actionlint",
            "actions",
            "check",
            "clean",
            "doctor",
            "drift",
            "fmt-check",
            "hooks",
            "just-lsp",
            "just-shellcheck",
            "links",
            "lint",
            "nix-lint",
            "pin",
            "pinact",
            "reuse",
            "typos",
            "update",
            "yamllint",
            "zizmor",
            "pm::bootstrap",
            "pm::changes",
            "pm::init",
            "pm::ready",
            "pm::sync",
            "pm::triage",
            "pm::validate",
            "agents::init",
            "agents::install",
            "agents::list",
            "agents::doctor",
        ),
        (),
    ),
    "pm::close": ("example-id",),
    "pm::skills": ("--harness", "claude"),
    "agents::skill": ("example/repo", "example-skill"),
    "agents::mcp": ("example", "https://example.org/mcp"),
    "agents::mcp-remove": ("example",),
    "agents::remove": ("example",),
}


@pytest.mark.parametrize("docker_development", [False, True])
def test_recipe_parity(render, just, docker_development):
    project = render(
        platforms=["linux", "windows"],
        management_tools=True,
        agent_setup=True,
        docker_development=docker_development,
    )
    recipes = dict(RECIPE_ARGUMENTS)
    if docker_development:
        recipes["image"] = ()
    assert set(just(project, "--summary").stdout.split()) == recipes.keys()
    listing = just(project, "--list", "--list-submodules").stdout
    for recipe, args in recipes.items():
        assert f"    {recipe.split('::')[-1]}" in listing
        just(project, "--yes", "--dry-run", recipe, *args)
    just(project, "fmt-check")


@pytest.mark.parametrize("path", ["justfile", ".config/just/pm.just"])
def test_just_lsp_reports_undefined_dependency(render, path):
    exe = shutil.which("just-lsp")
    if not exe:
        pytest.skip("just-lsp is required to analyze rendered recipes")

    project = render(management_tools=True)
    cmd = [exe, "analyze"]
    clean = subprocess.run(cmd, cwd=project, capture_output=True, encoding="utf-8")
    assert clean.returncode == 0, clean.stdout + clean.stderr
    assert "warning" not in clean.stdout + clean.stderr

    with (project / path).open("a", encoding="utf-8") as fp:
        fp.write("\n\ninvalid-recipe: undefined-dependency\n")

    res = subprocess.run(cmd, cwd=project, capture_output=True, encoding="utf-8")
    assert res.returncode != 0, res.stdout + res.stderr


def test_pm_skills_takes_harness_option(render, just):
    project = render(management_tools=True)
    just(
        project, "--unstable", "--fmt", "--check", "--justfile", ".config/just/pm.just"
    )
    for args in ([], ["--harness", "claude"]):
        res = just(project, "--dry-run", "pm", "skills", *args)
        assert "--dir .claude/skills" in res.stderr
    assert just(project, "pm", "skills", "--harness", "codex", check=False).returncode


def test_just_shellcheck_reports_shell_errors(render):
    exe = shutil.which("just-shellcheck")
    if not exe or not shutil.which("shellcheck"):
        pytest.skip("just-shellcheck and shellcheck are required to check recipes")

    project = render(management_tools=True, docker_development=True)
    clean = subprocess.run(exe, cwd=project, capture_output=True, encoding="utf-8")
    assert clean.returncode == 0, clean.stdout + clean.stderr

    with (project / "justfile").open("a", encoding="utf-8") as fp:
        fp.write('\n\n[script("sh")]\nbroken:\n    if true; then echo hi\n')
    res = subprocess.run(exe, cwd=project, capture_output=True, encoding="utf-8")
    assert res.returncode == 1
    assert "SC1073" in res.stdout + res.stderr


def test_strict_styles_reports_node_requirement(render, just, monkeypatch):
    project = render(framework="nuxt", integration_strict_styles=True)
    recipe = just(project, "--show", "check-styles").stdout
    script = dedent(recipe.split("\ncheck-styles *paths:\n", 1)[1])
    (project / "package.json").write_text("{}", encoding="utf-8")
    monkeypatch.chdir(project)
    monkeypatch.setattr(shutil, "which", lambda _: None)

    with pytest.raises(SystemExit, match=r"Node\.js 22\.22\.2\+.*24\.15\.0\+.*26\+"):
        exec(script, {})


@pytest.mark.parametrize(
    ("local", "remote", "failed"),
    [
        ("closed", "CLOSED", False),
        ("open", "CLOSED", True),
        ("closed", "OPEN", True),
    ],
)
def test_close_verifies_both_trackers(render, just, monkeypatch, local, remote, failed):
    project = render(management_tools=True)
    recipe = just(project, "--show", "pm::close").stdout
    script = dedent(recipe.split("\nclose *ids:\n", 1)[1])
    url = "https://github.com/acme/widget/issues/7"
    commands = Mock()
    commands.check_output.side_effect = map(
        json.dumps,
        [
            {"value": "acme/widget"},
            [{"status": local, "external_ref": url}],
            {"state": remote},
            [{"status": "closed", "external_ref": "github:8"}],
            {"state": "CLOSED"},
        ],
    )
    monkeypatch.setattr(subprocess, "run", commands.run)
    monkeypatch.setattr(subprocess, "check_output", commands.check_output)
    monkeypatch.setattr(sys, "argv", ["close", "demo-one", "demo-two"])
    monkeypatch.setenv("GITHUB_TOKEN", "token")

    with pytest.raises(SystemExit) as result:
        exec(script, {})

    assert result.value.code == failed
    assert commands.mock_calls == [
        call.check_output(
            ("bd", "config", "get", "github.repository", "--json"), encoding="utf-8"
        ),
        call.run(
            [
                "bd",
                "close",
                "--force",
                "--reason",
                "Completed",
                "--",
                "demo-one",
                "demo-two",
            ],
            check=True,
        ),
        call.run(
            ["bd", "github", "sync", "--prefer-local", "--issues", "demo-one,demo-two"],
            check=True,
        ),
        call.check_output(("bd", "show", "--json", "--", "demo-one"), encoding="utf-8"),
        call.check_output(
            ("gh", "issue", "view", url, "--json", "state"), encoding="utf-8"
        ),
        call.check_output(("bd", "show", "--json", "--", "demo-two"), encoding="utf-8"),
        call.check_output(
            ("gh", "issue", "view", "8", "--repo", "acme/widget", "--json", "state"),
            encoding="utf-8",
        ),
    ]


def test_close_reads_repository_and_token_from_environment(render, just, monkeypatch):
    project = render(management_tools=True)
    recipe = just(project, "--show", "pm::close").stdout
    script = dedent(recipe.split("\nclose *ids:\n", 1)[1])
    url = "https://github.com/acme/widget/issues/7"
    commands = Mock()
    commands.check_output.side_effect = [
        json.dumps({"value": ""}),
        "secret\n",
        json.dumps([{"status": "closed", "external_ref": url}]),
        json.dumps({"state": "CLOSED"}),
    ]
    monkeypatch.setattr(subprocess, "run", commands.run)
    monkeypatch.setattr(subprocess, "check_output", commands.check_output)
    monkeypatch.setattr(sys, "argv", ["close", "demo-one"])
    monkeypatch.setenv("GITHUB_REPOSITORY", "acme/widget")
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)

    with pytest.raises(SystemExit) as result:
        exec(script, {})

    assert result.value.code is False
    assert commands.mock_calls[1] == call.check_output(
        ["gh", "auth", "token"], encoding="utf-8"
    )
    assert commands.mock_calls[3] == call.run(
        ["bd", "github", "sync", "--prefer-local", "--issues", "demo-one"], check=True
    )


@pytest.mark.parametrize("platforms", [["linux"], ["linux", "windows"]])
@pytest.mark.parametrize(
    ("framework", "languages", "language_dirs"),
    [
        ("none", [], []),
        ("none", ["python"], [".venv", ".pytest_cache", ".ruff_cache"]),
        ("nuxt", [], [".nuxt", ".output", "node_modules"]),
        (
            "nuxt",
            ["python"],
            [
                ".venv",
                ".pytest_cache",
                ".ruff_cache",
                ".nuxt",
                ".output",
                "node_modules",
            ],
        ),
    ],
)
def test_clean_follows_languages(
    render, just, platforms, framework, languages, language_dirs
):
    project = render(platforms=platforms, framework=framework, languages=languages)
    targets = [".direnv", *language_dirs]
    justfile = (project / "justfile").read_text()
    assert f'[confirm("Delete {" ".join(targets)}?")]' in justfile
    assert justfile.count("\nclean:") == 1
    assert "\n\n\n" not in justfile
    for target in targets:
        folder = project / target
        folder.mkdir()
        (folder / "cache").touch()
    just(project, "--yes", "clean")
    just(project, "--yes", "clean")
    assert all(not (project / target).exists() for target in targets)
    assert (project / "README.md").exists()


@pytest.mark.parametrize(
    ("platforms", "use_mise"),
    [
        (["linux"], False),
        (["windows"], True),
        (["linux", "windows"], True),
    ],
)
def test_hook_shims_follow_platform_and_preserve_custom_hooks(
    render, just, platforms, use_mise
):
    project = render(platforms=platforms, languages=["typescript"])
    git(project, "init", "-q")
    just(project, "hooks")
    hook = project / ".git/hooks/pre-commit"
    shim = "#!/bin/sh\n# written by just hooks\n"
    if use_mise:
        shim += "if command -v mise >/dev/null 2>&1; then\n    exec mise exec -- {command}\nfi\n"
    shim += "exec {command}\n"
    installed = shim.format(
        command="prek run --config .config/prek.yaml --stage pre-commit"
    ).encode()
    commit_msg = shim.format(
        command='prek hook-impl --config .config/prek.yaml --hook-type commit-msg -- "$@"'
    )
    assert hook.read_bytes() == installed
    assert (project / ".git/hooks/commit-msg").read_bytes() == commit_msg.encode()
    just(project, "hooks")
    assert hook.read_bytes() == installed
    custom = b"#!/bin/sh\nexit 0\n"
    hook.write_bytes(custom)
    refused = just(project, "hooks", check=False)
    assert refused.returncode != 0
    assert "was not written by just hooks" in refused.stderr
    assert hook.read_bytes() == custom


def test_hooks_lint_staged_content(render):
    prek = shutil.which("prek")
    if not prek or not shutil.which("typos"):
        pytest.skip("prek and typos are required to check staged content")
    project = render(platforms=["linux", "windows"])
    config = ".config/prek.yaml"
    hooks = safe_load((project / config).read_text())["repos"][0]["hooks"]
    assert {hook["id"] for hook in hooks} == {
        "reuse",
        "typos",
        "actionlint",
        "yamllint",
        "rumdl",
        "gitleaks",
    }
    git(project, "init", "-q")
    text = project / "sample.txt"
    clean_text = "The message.\n"
    misspelled_text = clean_text.replace("he", "eh", 1)
    text.write_text(clean_text)
    (project / "flake.lock").write_text(misspelled_text)
    git(project, "add", config, ".config/text/typos.toml", "flake.lock", text.name)

    text.write_text(misspelled_text)
    command = [prek, "run", "--config", config, "--stage", "pre-commit", "typos"]
    result = subprocess.run(command, cwd=project, capture_output=True, encoding="utf-8")
    assert result.returncode == 0, result.stdout + result.stderr
    assert text.read_text() == misspelled_text

    git(project, "add", text.name)
    text.write_text(clean_text)
    result = subprocess.run(command, cwd=project, capture_output=True, encoding="utf-8")
    assert result.returncode == 1, result.stdout + result.stderr
    assert "sample.txt" in result.stdout
    assert text.read_text() == clean_text


def test_drift_checks_installed_versions(render, just):
    project = render(platforms=["linux", "windows"])
    version = just(project, "--version").stdout.split()[1]
    major, minor, patch = map(int, version.split("."))
    config = project / ".config/mise.toml"
    config.write_text(f'[tools]\n"aqua:casey/just" = "{version}"\n', encoding="utf-8")
    assert just(project, "drift").stdout == ""
    config.write_text(
        f'[tools]\n"github:example/just-cli" = {{ version = "{major}.{minor}.{patch + 1}", bin = "just" }}\n',
        encoding="utf-8",
    )
    assert "warn: just is" in just(project, "drift").stdout
    config.write_text(
        f'[tools]\n"aqua:casey/just" = "{major}.{minor + 1}.0"\n', encoding="utf-8"
    )
    drift = just(project, "drift", check=False)
    assert drift.returncode != 0
    assert "drift: just is" in drift.stdout


@pytest.mark.parametrize("optional", [False, True])
def test_reuse_lints_rendered_project(render, just, optional):
    project = render(
        platforms=["linux", "windows"],
        management_tools=True,
        agent_setup=optional,
        docker_development=optional,
        renovate=optional,
        release=optional,
        github_repo="example/demo",
    )
    just(project, "reuse")


@pytest.mark.skipif(
    not all(shutil.which(tool) for tool in ("bd", "specscore")),
    reason="bd and SpecScore are required to initialize management tools",
)
def test_pm_init_sets_up_management_tools(render, just):
    project = render(management_tools=True)
    assert not (project / ".beads").exists()
    assert not (project / "openspec").exists()
    git(project, "init", "-q", "-b", "main")

    just(project, "pm", "init")

    assert (project / ".beads/metadata.json").is_file()
    assert (project / ".beads/embeddeddolt").is_dir()
    assert (project / "docs/specscore.yaml").is_file()
    assert not (project / "openspec").exists()
    value = subprocess.check_output(
        ["bd", "config", "get", "export.auto", "--json"], cwd=project
    )
    assert json.loads(value)["value"] == "true"


@pytest.mark.skipif(
    not shutil.which("specscore"), reason="SpecScore is required to validate specs"
)
def test_pm_validate_on_fresh_render(render, just):
    project = render(management_tools=True)
    just(project, "pm", "validate")

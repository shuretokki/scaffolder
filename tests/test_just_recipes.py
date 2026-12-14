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
        result = subprocess.run([executable, *args], cwd=project, capture_output=True, encoding="utf-8")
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
    assert "check:" in justfile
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
    assert "drift:" in (project / "justfile").read_text()
    assert "winget install Microsoft.PowerShell" in (project / ".github/CONTRIBUTING.md").read_text()
    assert "  node_modules/\n" in (project / ".config/yamllint.yaml").read_text()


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
    assert f"mod pm '{source.relative_to(ROOT).as_posix()}'" in (ROOT / "justfile").read_text()

    project = render(
        management_tools=True, project_name="scaffolder", release=True,
        github_repo="shuretokki/scaffolder",
    )
    assert (project / ".config/just/pm.just").read_bytes() == source.read_bytes()
    assert just(ROOT, "--list", "pm").stdout == just(project, "--list", "pm").stdout


@pytest.mark.parametrize("management", [False, True])
def test_windows_ci_bootstraps_before_ready(render, management):
    project = render(platforms=["windows"], management_tools=management)
    workflow = safe_load((project / ".github/workflows/checks.yml").read_text())
    steps = workflow["jobs"]["windows"]["steps"]
    checkout = next(step for step in steps if step.get("uses", "").startswith("actions/checkout@"))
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
    project = render(platforms=["windows" if windows else "linux"], management_tools=management)
    guide = (project / ".github/CONTRIBUTING.md").read_text()
    assert ("Native Windows requires PowerShell 7" in guide) is windows
    assert ("run recipes through `mise exec -- just`" in guide) is windows
    if management:
        fresh_clone = next(line for line in guide.splitlines() if "On a fresh clone" in line)
        assert fresh_clone.index("`just pm bootstrap`") < fresh_clone.index("`just pm ready`")
    else:
        assert "`just pm bootstrap`" not in guide
        assert "`just pm ready`" not in guide


@pytest.mark.parametrize("platforms", [["linux"], ["linux", "macos", "windows"]])
def test_flake_always_installs_just(render, platforms):
    project = render(platforms=platforms)
    flake = (project / "flake.nix").read_text()
    assert "devShells.default = pkgs.mkShell" in flake
    assert "import ./nix/packages.nix pkgs" in flake
    assert "pkgs.just" in (project / "nix/packages.nix").read_text()
    assert "use flake" in (project / ".envrc").read_text().splitlines()
    assert not list(project.glob("devenv.*"))


RECIPE_ARGUMENTS = {
    **dict.fromkeys((
        "actionlint", "actions", "check", "clean", "doctor", "drift", "fmt-check", "hooks",
        "links", "lint", "pin", "pinact", "reuse", "typos", "update", "yamllint", "zizmor",
        "pm::bootstrap", "pm::changes", "pm::init", "pm::ready",
        "pm::sync", "pm::triage", "pm::validate", "agents::init", "agents::install", "agents::list", "agents::doctor",
    ), ()),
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
        platforms=["linux", "windows"], management_tools=True, agent_setup=True,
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


@pytest.mark.parametrize("options", [
    {"languages": ["typescript"]},
    {"languages": ["nuxt"]},
    {
        "platforms": ["linux", "macos", "windows"],
        "languages": ["typescript", "python", "nuxt"],
        "management_tools": True,
        "agent_setup": True,
        "renovate": True,
        "release": True,
        "github_repo": "example/demo-project",
    },
], ids=["typescript-docker", "nuxt-docker", "all-options"])
def test_composed_recipes_format(render, just, options):
    project = render(docker_development=True, **options)
    just(project, "fmt-check")


@pytest.mark.parametrize(("local", "remote", "failed"), [
    ("closed", "CLOSED", False),
    ("open", "CLOSED", True),
    ("closed", "OPEN", True),
])
def test_close_verifies_both_trackers(render, just, monkeypatch, local, remote, failed):
    project = render(management_tools=True)
    recipe = just(project, "--show", "pm::close").stdout
    script = dedent(recipe.split("\nclose *ids:\n", 1)[1])
    url = "https://github.com/acme/widget/issues/7"
    commands = Mock()
    commands.check_output.side_effect = map(json.dumps, [
        {"value": "acme/widget"},
        [{"status": local, "external_ref": url}],
        {"state": remote},
        [{"status": "closed", "external_ref": "github:8"}],
        {"state": "CLOSED"},
    ])
    monkeypatch.setattr(subprocess, "run", commands.run)
    monkeypatch.setattr(subprocess, "check_output", commands.check_output)
    monkeypatch.setattr(sys, "argv", ["close", "demo-one", "demo-two"])
    monkeypatch.setenv("GITHUB_TOKEN", "token")

    with pytest.raises(SystemExit) as result:
        exec(script, {})

    assert result.value.code == failed
    assert commands.mock_calls == [
        call.check_output(("bd", "config", "get", "github.repository", "--json"), encoding="utf-8"),
        call.run(["bd", "close", "--force", "--reason", "Completed", "--", "demo-one", "demo-two"], check=True),
        call.run(["bd", "github", "sync", "--prefer-local", "--issues", "demo-one,demo-two"], check=True),
        call.check_output(("bd", "show", "--json", "--", "demo-one"), encoding="utf-8"),
        call.check_output(("gh", "issue", "view", url, "--json", "state"), encoding="utf-8"),
        call.check_output(("bd", "show", "--json", "--", "demo-two"), encoding="utf-8"),
        call.check_output(("gh", "issue", "view", "8", "--repo", "acme/widget", "--json", "state"), encoding="utf-8"),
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
    assert commands.mock_calls[1] == call.check_output(["gh", "auth", "token"], encoding="utf-8")
    assert commands.mock_calls[3] == call.run(["bd", "github", "sync", "--prefer-local", "--issues", "demo-one"], check=True)


@pytest.mark.parametrize("platforms", [["linux"], ["linux", "windows"]])
@pytest.mark.parametrize(("languages", "language_dirs"), [
    ([], []),
    (["python"], [".venv", ".pytest_cache", ".ruff_cache"]),
    (["nuxt"], [".nuxt", ".output", "node_modules"]),
    (["python", "nuxt"], [".venv", ".pytest_cache", ".ruff_cache", ".nuxt", ".output", "node_modules"]),
])
def test_clean_follows_languages(render, just, platforms, languages, language_dirs):
    project = render(platforms=platforms, languages=languages)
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


@pytest.mark.parametrize(("platforms", "use_mise"), [
    (["linux"], False),
    (["windows"], True),
    (["linux", "windows"], True),
])
def test_hook_shims_follow_platform_and_preserve_custom_hooks(render, just, platforms, use_mise):
    project = render(platforms=platforms, languages=["typescript"])
    git(project, "init", "-q")
    just(project, "hooks")
    hook = project / ".git/hooks/pre-commit"
    shim = "#!/bin/sh\n# written by just hooks\n"
    if use_mise:
        shim += 'if command -v mise >/dev/null 2>&1; then\n    exec mise exec -- {command}\nfi\n'
    shim += "exec {command}\n"
    installed = shim.format(command="prek run --config .config/prek.yaml --stage pre-commit").encode()
    commit_msg = shim.format(command='prek hook-impl --config .config/prek.yaml --hook-type commit-msg -- "$@"')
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
    assert {hook["id"] for hook in hooks} == {"reuse", "typos", "actionlint", "yamllint", "rumdl", "gitleaks"}
    git(project, "init", "-q")
    text = project / "sample.txt"
    clean_text = "The message.\n"
    misspelled_text = clean_text.replace("he", "eh", 1)
    text.write_text(clean_text)
    (project / "flake.lock").write_text(misspelled_text)
    git(project, "add", config, ".config/typos.toml", "flake.lock", text.name)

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
    config.write_text(f'[tools]\n"aqua:casey/just" = "{major}.{minor + 1}.0"\n', encoding="utf-8")
    drift = just(project, "drift", check=False)
    assert drift.returncode != 0
    assert "drift: just is" in drift.stdout


def test_typescript_recipes_wait_for_source_and_tests(render, just):
    project = render(languages=["typescript"], skip_typescript_sample=True)

    for recipe, message in (
        ("test", "Add unit tests under test/unit/"),
        ("coverage", "Add unit tests under test/unit/"),
        ("ast-grep", "Add source under src/ to run the scan."),
        ("depcruise", "Add source under src/ or tests under test/"),
        ("semgrep", "Add source under src/ or tests under test/"),
    ):
        result = just(project, "--dry-run", recipe)
        assert message in result.stderr + result.stdout

    (project / "src").mkdir()
    (project / "test/unit").mkdir(parents=True)
    result = just(project, "--dry-run", "test")
    assert "bun test" in result.stderr + result.stdout
    result = just(project, "--dry-run", "depcruise")
    assert "/.config/.dependency-cruiser-reporter.mjs' src test" in result.stderr + result.stdout


def test_nuxt_recipes_use_app_paths(render, just):
    project = render(languages=["nuxt"])
    result = just(project, "--dry-run", "lint-ts")
    assert "Add package.json" in result.stderr + result.stdout

    (project / "package.json").write_text("{}")
    (project / "nuxt.config.ts").touch()
    for name in ("app", "server", "tests"):
        (project / name).mkdir()

    result = just(project, "--dry-run", "lint-ts")
    commands = result.stderr + result.stdout
    assert "oxfmt --check app server tests" in commands
    assert commands.index("nuxt prepare") < commands.index("oxlint --config")
    assert commands.index("oxlint --config") < commands.index("eslint . --max-warnings 0")
    result = just(project, "--dry-run", "depcruise")
    assert "/.config/.dependency-cruiser-reporter.mjs' app server tests" in result.stderr + result.stdout


@pytest.mark.parametrize("optional", [False, True])
def test_reuse_lints_rendered_project(render, just, optional):
    project = render(
        platforms=["linux", "windows"], management_tools=True, agent_setup=optional,
        docker_development=optional, renovate=optional, release=optional, github_repo="example/demo",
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
    value = subprocess.check_output(["bd", "config", "get", "export.auto", "--json"], cwd=project)
    assert json.loads(value)["value"] == "true"


@pytest.mark.skipif(not shutil.which("specscore"), reason="SpecScore is required to validate specs")
def test_pm_validate_on_fresh_render(render, just):
    project = render(management_tools=True)
    just(project, "pm", "validate")

import json
import os
import subprocess
import tomllib

import pytest
from conftest import TAG, git
from copier import run_copy
from test_just_recipes import just
from yaml import safe_load


PINS = {
    "html-validate": "11.28.0",
    "postcss-html": "2.0.1",
    "stylelint": "18.2.0",
    "stylelint-config-standard": "41.1.0",
    "stylelint-no-unsupported-browser-features": "8.1.2",
    "stylelint-order": "9.0.0",
    "stylelint-plugin-logical-css": "2.1.1",
}
STYLE_CONFIGS = {".config/styles/htmlvalidate.config.mjs", ".config/styles/stylelint.config.mjs"}


def tool_manifests(framework, languages):
    return [
        path
        for language, path in (
            ("typescript", "package.json"),
            ("nuxt", ".config/nuxt/package.json"),
        )
        if language in languages or (language == "nuxt" and framework == "nuxt")
    ]


def render(
    project, scratch_template, answers, languages, enabled=None, framework="none"
):
    data = {**answers, "languages": languages, "framework": framework}
    if enabled is not None:
        data["integration_strict_styles"] = enabled
    run_copy(str(scratch_template), project, data=data, defaults=True, vcs_ref=TAG)


@pytest.mark.parametrize(
    ("framework", "languages", "css_dir"),
    [
        ("none", ["typescript"], "src/styles"),
        ("sveltekit", ["typescript"], "src/styles"),
        ("nuxt", [], "app/assets/css"),
        ("nuxt", ["typescript"], "app/assets/css"),
    ],
)
def test_enabled_styles(
    tmp_path, scratch_template, answers, framework, languages, css_dir
):
    data = {**answers, "platforms": ["linux", "windows"], "renovate": True}
    render(
        tmp_path, scratch_template, data, languages, enabled=True, framework=framework
    )

    for manifest in tool_manifests(framework, languages):
        package = json.loads((tmp_path / manifest).read_text(encoding="utf-8"))
        tools = package["devDependencies"]
        assert {name: tools[name] for name in PINS} == PINS
        assert tools["oxfmt"] == "0.81.0"
    assert (tmp_path / "package.json").exists() == ("typescript" in languages)
    renovate = json.loads(
        (tmp_path / ".github/renovate.json").read_text(encoding="utf-8")
    )
    assert "config:recommended" in renovate["extends"]
    config = (tmp_path / ".config/styles/stylelint.config.mjs").read_text(encoding="utf-8")
    assert all(f"./{css_dir}/{name}.css" in config for name in ("theme", "density"))
    assert "last 2 iOS versions" in (tmp_path / ".browserslistrc").read_text(encoding="utf-8")
    knip = json.loads((tmp_path / ".config/lint/knip.json").read_text(encoding="utf-8"))
    assert STYLE_CONFIGS.issubset(knip["entry"])

    justfile = (tmp_path / "justfile").read_text(encoding="utf-8")
    check = next(
        line
        for line in justfile.splitlines()
        if line.startswith('check mode="standard":')
    )
    assert "check-styles" in check.split()
    assert "alias lint-styles := check-styles" in justfile
    hooks = safe_load((tmp_path / ".config/prek.yaml").read_text(encoding="utf-8"))
    hook = next(
        hook for hook in hooks["repos"][0]["hooks"] if hook["id"] == "lint-styles"
    )
    assert hook["entry"] == "just lint-styles --"
    extensions = "css|vue|html|svelte" if framework == "sveltekit" else "css|vue|html"
    assert hook["files"] == rf"\.({extensions})$"
    assert hook["stages"] == ["pre-commit"]

    jobs = safe_load(
        (tmp_path / ".github/workflows/checks.yml").read_text(encoding="utf-8")
    )["jobs"]
    ci_job = "nuxt" if framework == "nuxt" else "typescript"
    steps = jobs[ci_job]["steps"]
    assert ("typescript" in jobs) == (ci_job == "typescript")
    commands = "\n".join(step["run"] for step in steps if "run" in step)
    assert commands.index("bun install --frozen-lockfile") < commands.index(
        "nix develop --command just"
    )
    assert 'check "$CHECK_MODE" </dev/null' in commands
    windows = [step["run"] for step in jobs["windows"]["steps"] if "run" in step]
    installs = [
        index
        for index, command in enumerate(windows)
        if "bun install --frozen-lockfile" in command
    ]
    assert len(installs) == 1
    assert installs[0] < next(
        index
        for index, command in enumerate(windows)
        if "just check $env:CHECK_MODE" in command
    )
    pins = tomllib.loads((tmp_path / ".config/mise.toml").read_text(encoding="utf-8"))[
        "tools"
    ]
    assert pins["node"] == "24.16.0"
    assert pins["bun"] == "1.3.13"


@pytest.mark.parametrize(
    ("framework", "languages", "enabled"),
    [
        ("none", ["typescript"], None),
        ("nuxt", [], None),
        ("none", ["python"], True),
    ],
)
def test_inactive_styles(
    tmp_path, scratch_template, answers, framework, languages, enabled
):
    render(tmp_path, scratch_template, answers, languages, enabled, framework)

    assert all(not (tmp_path / path).exists() for path in STYLE_CONFIGS | {".browserslistrc"})
    assert not (tmp_path / "tools/stylelint").exists()
    justfile = (tmp_path / "justfile").read_text(encoding="utf-8")
    assert "lint-styles" not in justfile
    assert "check-styles" not in justfile
    assert "lint-styles" not in (tmp_path / ".config/prek.yaml").read_text(
        encoding="utf-8"
    )
    saved = safe_load((tmp_path / ".config/.copier.yml").read_text(encoding="utf-8"))
    if enabled is None:
        assert saved["integration_strict_styles"] is False
        knip = json.loads((tmp_path / ".config/lint/knip.json").read_text(encoding="utf-8"))
        assert STYLE_CONFIGS.isdisjoint(knip["entry"])
    for manifest in tool_manifests(framework, languages):
        package = tmp_path / manifest
        assert PINS.keys().isdisjoint(
            json.loads(package.read_text(encoding="utf-8"))["devDependencies"]
        )
    assert (tmp_path / "package.json").exists() == ("typescript" in languages)
    assert (tmp_path / ".config/nuxt/package.json").exists() == (framework == "nuxt")


@pytest.mark.parametrize(
    "options",
    [
        {"languages": ["typescript"]},
        {"framework": "nuxt", "languages": []},
        {
            "platforms": ["linux", "macos", "windows"],
            "framework": "nuxt",
            "languages": ["typescript", "python"],
            "management_tools": True,
            "agent_setup": True,
            "renovate": True,
            "release": True,
            "integration_strict_styles": True,
            "github_repo": "example/demo-project",
        },
    ],
    ids=["typescript-docker", "nuxt-docker", "all-options"],
)
def test_composed_recipes_format(tmp_path, scratch_template, answers, just, options):
    data = {**answers, **options, "docker_development": True}
    render(
        tmp_path,
        scratch_template,
        data,
        options.get("languages", []),
        framework=options.get("framework", "none"),
    )
    just(tmp_path, "fmt-check")


def test_typescript_recipes_wait_for_source_and_tests(
    tmp_path, scratch_template, answers, just
):
    render(
        tmp_path,
        scratch_template,
        {**answers, "skip_typescript_sample": True},
        ["typescript"],
    )

    for recipe, message in (
        ("test", "Add unit tests under test/unit/"),
        ("coverage", "Add unit tests under test/unit/"),
        ("ast-grep", "Add source under src/ to run the scan."),
        ("depcruise", "Add source under src/ or tests under test/"),
        ("semgrep", "Add source under src/ or tests under test/"),
    ):
        result = just(tmp_path, "--dry-run", recipe)
        assert message in result.stderr + result.stdout

    (tmp_path / "src").mkdir()
    (tmp_path / "test/unit").mkdir(parents=True)
    result = just(tmp_path, "--dry-run", "test")
    assert "bun test" in result.stderr + result.stdout
    result = just(tmp_path, "--dry-run", "depcruise")
    assert (
        "/.config/lint/.dependency-cruiser-reporter.mjs' src test"
        in result.stderr + result.stdout
    )


def test_nuxt_recipes_use_app_paths(tmp_path, scratch_template, answers, just):
    render(tmp_path, scratch_template, answers, [], framework="nuxt")
    result = just(tmp_path, "--dry-run", "lint-ts")
    assert "Add package.json" in result.stderr + result.stdout

    (tmp_path / "package.json").write_text("{}", encoding="utf-8")
    (tmp_path / "nuxt.config.ts").touch()
    for name in ("app", "server", "tests"):
        (tmp_path / name).mkdir()

    result = just(tmp_path, "--dry-run", "lint-ts")
    commands = result.stderr + result.stdout
    assert "oxfmt --check app server tests" in commands
    assert commands.index("nuxt prepare") < commands.index("oxlint --config")
    assert commands.index("oxlint --config") < commands.index(
        "eslint . --max-warnings 0"
    )
    result = just(tmp_path, "--dry-run", "depcruise")
    assert (
        "/.config/lint/.dependency-cruiser-reporter.mjs' app server tests"
        in result.stderr + result.stdout
    )


def test_nuxt_style_recipe_without_manifest(tmp_path, scratch_template, answers, just):
    render(tmp_path, scratch_template, answers, [], enabled=True, framework="nuxt")
    git(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / "index.html").write_text("<main>Sample</main>\n", encoding="utf-8")

    res = just(tmp_path, "check-styles")
    assert "Add package.json and install dependencies to run this check." in res.stdout


def test_svelte_lint_recipe_ignores_generated_files(
    tmp_path, scratch_template, answers
):
    render(
        tmp_path,
        scratch_template,
        {**answers, "framework": "sveltekit"},
        ["typescript"],
        framework="sveltekit",
    )

    justfile = (tmp_path / "justfile").read_text(encoding="utf-8")
    lint_ts = justfile.split("lint-ts:", 1)[1].splitlines()[1]
    assert '--ignore-pattern "**/*.svelte"' in lint_ts
    assert '--ignore-pattern "src/app.d.ts"' in lint_ts


@pytest.mark.skipif(
    os.environ.get("STRICT_STYLES_RUNTIME") != "1",
    reason="Requires Bun, Node.js, Just, uv, and npm registry access",
)
def test_style_recipe(tmp_path, scratch_template, answers):
    render(tmp_path, scratch_template, answers, ["typescript"], True, "sveltekit")
    git(tmp_path, "init", "-q", "-b", "main")

    def run(*command):
        return subprocess.run(
            command, cwd=tmp_path, capture_output=True, encoding="utf-8", check=False
        )

    listed = run("just", "--list")
    assert listed.returncode == 0, listed.stderr
    assert "Check CSS and HTML rules and formatting." in listed.stdout
    installed = run("bun", "install")
    assert installed.returncode == 0, installed.stderr
    path = tmp_path / "tsconfig.json"
    cfg = json.loads(path.read_text(encoding="utf-8"))
    cfg["compilerOptions"].update(allowJs=True, checkJs=True, skipLibCheck=True)
    path.write_text(json.dumps(cfg), encoding="utf-8")
    checked = run("just", "typecheck")
    assert checked.returncode == 0, checked.stdout + checked.stderr

    (tmp_path / "src/styles").mkdir()
    density = "src/styles/density.css"
    component = "src/card styles.vue"
    page = "index.html"
    (tmp_path / density).write_text(
        ":root { --space-small: 8px; --space-alias: var(--space-small, 4px); }\n",
        encoding="utf-8",
    )
    (tmp_path / component).write_text(
        '<template><div class="card" /></template>\n<style scoped>\n'
        ".card { --space-card: var(--space-alias);\n\n"
        " padding: calc(var(--space-card, var(--space-small, 0)) * 2) 0; margin: auto;"
        " grid-area: tan; animation-name: blue; container-name: coral; }\n</style>\n",
        encoding="utf-8",
    )
    (tmp_path / page).write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8" /><title>Sample</title></head>'
        '<body><main><h1>Sample</h1><img src="card.png" alt="Card" width="64" height="64" /></main></body></html>\n',
        encoding="utf-8",
    )
    ignored = [tmp_path / "src" / name / "example.html" for name in ("vendor", ".nuxt")]
    html = '<p    style="color: red">Example</p>\n'
    for path in ignored:
        path.parent.mkdir()
        path.write_text(html, encoding="utf-8")
    (tmp_path / "src/app.html").write_text(
        '<div style="display: contents">%sveltekit.body%</div>\n', encoding="utf-8"
    )
    svelte = "src/panel styles.svelte"
    panel = tmp_path / svelte
    good_css = (
        "<style>\n.card :global(.icon) { padding: var(--space-small); }\n</style>\n"
    )
    markup = '<div class="card"><span class="icon">Sample</span></div>\n'
    panel.write_text(markup + good_css, encoding="utf-8")
    (tmp_path / "src/plain.svelte").write_text(markup, encoding="utf-8")
    generated = ".svelte-kit/generated.svelte"
    (tmp_path / generated).parent.mkdir()
    bad_css = good_css.replace("var(--space-small)", "7px")
    (tmp_path / generated).write_text(markup + bad_css, encoding="utf-8")
    git(tmp_path, "add", "-f", generated)
    res = run("just", "format", "--check")
    assert res.returncode != 0
    for name in (page, "card styles.vue", "density.css"):
        assert name in res.stdout + res.stderr
    res = run("just", "format")
    assert res.returncode == 0, res.stdout + res.stderr
    assert all(path.read_text(encoding="utf-8") == html for path in ignored)
    res = run("just", "format", "--check")
    assert res.returncode == 0, res.stdout + res.stderr
    clean = run("just", "check-styles")
    assert clean.returncode == 0, clean.stdout + clean.stderr

    res = run("just", "lint-styles", "--", svelte, generated)
    assert res.returncode == 0, res.stdout + res.stderr
    panel.write_text(markup + bad_css, encoding="utf-8")
    for args in (("lint-styles", "--", svelte), ("check-styles",)):
        res = run("just", *args)
        assert res.returncode != 0
        assert "design/spacing-tokens-only" in res.stdout + res.stderr
    panel.write_text(markup + good_css, encoding="utf-8")

    path = tmp_path / page
    path.write_text(
        path.read_text(encoding="utf-8").replace(' width="64"', ""), encoding="utf-8"
    )
    bad_markup = run("just", "check-styles")
    assert bad_markup.returncode != 0
    assert "design/img-dimensions" in bad_markup.stdout + bad_markup.stderr

    path = tmp_path / density
    path.write_text(
        path.read_text(encoding="utf-8").replace("8px", "7px"), encoding="utf-8"
    )
    bad_spacing = run("just", "check-styles", "--", density)
    assert bad_spacing.returncode != 0
    assert "design/spacing-scale" in bad_spacing.stdout + bad_spacing.stderr
    passed_path = run("just", "lint-styles", "--", component)
    assert passed_path.returncode == 0, passed_path.stdout + passed_path.stderr

    path.write_text(
        ":root { --offset: 8px; --space-alias: var(--offset); }\n", encoding="utf-8"
    )
    res = run("just", "check-styles", "--", density)
    assert res.returncode != 0
    assert "design/spacing-scale" in res.stdout + res.stderr

    path = tmp_path / component
    path.write_text(
        "<style scoped>\n.card { padding: var(--offset); padding-inline: calc(var(--offset) * 2);"
        " padding-block: var(--space-small, var(--offset)); margin: 7px; color: tan;"
        " border: solid blue; background: var(--image) coral; outline: var(--width) solid #123; }\n</style>\n",
        encoding="utf-8",
    )
    bad_component = run("just", "lint-styles", "--", component)
    assert bad_component.returncode != 0
    msg = bad_component.stdout + bad_component.stderr
    assert msg.count("Use a spacing token, unitless zero") == 4
    assert msg.count("Use a colour, radius, or shadow token") == 4

    path.write_text(
        "<style scoped>\n.card { --space-card: var(--space-shadow); --accent: rgb(0 0 0); }\n</style>\n",
        encoding="utf-8",
    )
    res = run("just", "check-styles", "--", component)
    assert res.returncode != 0
    msg = res.stdout + res.stderr
    assert "reference a spacing token." in msg
    assert "Use a colour, radius, or shadow token for --accent." in msg

    (tmp_path / "long.css").write_text("/* sample */\n" * 401, encoding="utf-8")
    long_stylesheet = run("just", "lint-styles", "--", "long.css")
    assert long_stylesheet.returncode != 0
    assert "design/max-file-lines" in long_stylesheet.stdout + long_stylesheet.stderr

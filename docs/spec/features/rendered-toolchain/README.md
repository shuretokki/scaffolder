---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Rendered toolchain

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/rendered-toolchain?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/rendered-toolchain?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/rendered-toolchain?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/rendered-toolchain?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Rendered projects ship a check toolchain and can opt into project management with Beads and SpecScore.

## Problem

Rendered projects carry the same checks as this repository.

## Behavior

### Check toolchain always renders

Every rendered project SHALL carry a Nix development shell with the check tools, the git hooks that run them, and a checks workflow.

### Config files are grouped by purpose

For issue #260, rendered projects SHALL group config files in `.config`.

| Folder | Files |
| --- | --- |
| `lint/` | Oxlint, ESLint, Knip and dependency-cruiser |
| `rules/` | ast-grep rules with their tests, and Semgrep |
| `styles/` | Stylelint and html-validate |
| `test/` | Playwright and Stryker |
| `text/` | typos, yamllint, lychee and commitlint |
| `security/` | Gitleaks |

`mise.toml`, `rumdl.toml`, `prek.yaml`, Ruff files and Copier answers SHALL stay directly in `.config`. A file SHALL stay at your project's root when its tool or editor finds it only there. Size Limit's config SHALL stay there too, because its paths start at its own folder.

Updating a project from a release before 0.1.35 SHALL move each config and merge its local edits. A config that a project deleted SHALL stay deleted. A conflict SHALL leave markers in its new file and print that path. Relative paths that a project added itself need a manual fix, because a config now sits in a deeper folder.

### Web code wraps at 72 characters

For issue #263, projects with TypeScript SHALL render `max_line_length = 72` for script, style, markup and component files. SvelteKit projects SHALL format `.svelte` files. Python SHALL keep its own width.

### Strict rules reach source files

For issues #259 and #264, strict Oxlint rules SHALL apply to files in `src`, `test` and Nuxt's app folders. Docstrings in source files SHALL describe each parameter and return value. A function without a docstring SHALL pass. `just lint-svelte` SHALL fail on Svelte compiler warnings.

### Browser tests cover phones and Firefox

For issue #265, `just e2e` SHALL run each Playwright test in desktop Chromium, on a phone screen and in Firefox. It SHALL pass extra arguments to Playwright.

### Built pages are checked

For issue #265, projects with strict styles SHALL include `just audit-html`, which validates each HTML page in a build folder. Its config SHALL allow whitespace and attribute styles that frameworks generate. A missing build folder SHALL fail with a message that asks for a build.

### Recipe analysis runs with lint

`just lint` SHALL use just-lsp to analyze its root justfile, imports and modules. Analysis errors SHALL fail `just lint`. Analysis warnings alone SHALL allow `just lint` to pass.

`just lint` SHALL run just-shellcheck 0.1.0 with ShellCheck to check shell code in its root justfile, imports and modules. A failed just-shellcheck run SHALL fail `just lint`.

### Nix checks run with lint

On Linux and macOS, `just lint` SHALL run nixfmt, statix and deadnix to check Nix formatting, style and unused code. A failed Nix check SHALL fail `just lint`.

Native Windows SHALL skip these checks because nixfmt, statix and deadnix have no native Windows builds. Windows contributors can run these checks in WSL or rely on CI.

### TypeScript checks use locked dependencies

When `typescript` is selected, the Linux TypeScript job and any rendered Windows job SHALL run `bun install --frozen-lockfile` before `just check`. The project SHALL include the `bun.lock` produced during the setup described in its contribution guide.

### TypeScript shared checks have execution limits

For issue #167, the `depcruise` recipe SHALL run dependency-cruiser under Node using `bunx --no-install`. The Linux TypeScript CI job SHALL set job, step, and command timeouts for the shared checks and run them with standard input closed. The limits sit well above the normal runtime of the shared checks and exist only to turn a hang into a failure within minutes.

### TypeScript browser tests follow an answer

Answer `integration_e2e` SHALL add the Playwright config, smoke test, dependency pin, `just e2e` recipe, formatting input and guide instructions when enabled. New TypeScript copies SHALL default to off. On update, projects that already selected TypeScript SHALL keep browser testing when they have no saved or supplied answer for `integration_e2e`.

### TypeScript mutation tests follow an answer

Answer `integration_mutation` SHALL add the Stryker config, dependency pin, `just mutate` recipe, formatting input and guide instructions when enabled. New TypeScript copies SHALL default to off. On update, projects that already selected TypeScript SHALL keep mutation testing when they have no saved or supplied answer for `integration_mutation`.

### TypeScript sample files follow an answer

Answer `skip_typescript_sample` SHALL default to false. When true, the template SHALL skip the `languages/typescript-sample` module, which provides `src/index.ts`, `test/unit/parse-label.test.ts` and their dependency pins. The checks SHALL accept a project that has yet to add source or unit tests.

### Management tools follow an answer

Answer `management_tools` SHALL decide whether SpecScore, `bd`, and the `pm` module render.

### Shared Just recipes have one source

Each shared recipe file SHALL have one source in the template. The Scaffolder justfile SHALL load the shared `pm` file directly with `mod`, and Copier SHALL copy its contents verbatim for projects with management tools enabled.

### Windows authenticates Git during bootstrap

When management tools are enabled, the Windows job SHALL use its read-only `GITHUB_TOKEN` to authenticate Git during `just pm bootstrap`. The bootstrap step SHALL mask the encoded credential and pass the authorization header through the process environment for the GitHub server. Checkout SHALL keep `persist-credentials: false`.

### The answers file lives under .config

New projects SHALL save their Copier answers in `.config/.copier.yml`. The rendered `just update` recipe SHALL pass `--answers-file .config/.copier.yml` to `copier update`, because Copier reads the answers file name from the command line during an update. The first update of an existing project without the flag SHALL read `.copier-answers.yml` and write `.config/.copier.yml` in its place.

### Update survives an answer change

Changing `management_tools` with `copier update` SHALL add or remove only the management integration.

## Acceptance Criteria

### Default render

- **WHEN** a project renders with default answers.
- **THEN** `flake.nix` imports `nix/packages.nix`, which lists `reuse`, `typos`, `yamllint`, `just-lsp`, `just-shellcheck`, `shellcheck`, `lychee`, `zizmor`, `pinact`, `actionlint`, `nixfmt`, `statix` and `deadnix`.
- **AND** `.github/workflows/checks.yml` runs `reuse`, `typos`, `zizmor`, `lychee`, `actionlint`, `yamllint`, `just-lsp`, `just-shellcheck`, `nixfmt`, `statix` and `deadnix`.

### Recipe errors fail lint

- **WHEN** just-lsp reports an error in a project's root justfile, an imported file or a module.
- **THEN** `just lint` fails.
- **WHEN** just-lsp reports only warnings and all other linters pass.
- **THEN** `just lint` passes.
- **WHEN** just-shellcheck reports a shell syntax error in a recipe.
- **THEN** `just lint` fails.

### Nix formatting errors fail lint

- **WHEN** you run `just lint` on Linux or macOS with an unformatted `flake.nix` or `.nix` file under `nix/`.
- **THEN** `just lint` fails.

### Workflow follows the repository rules

- **WHEN** the workflow renders.
- **THEN** every action is pinned to a full commit SHA.
- **AND** `permissions: {}` sits at the top, with grants per job.

### TypeScript checks run on Linux and Windows

- **WHEN** a TypeScript project renders with Linux and Windows selected.
- **THEN** the Linux TypeScript job and the Windows job each install the locked Bun dependencies before `just check`.
- **WHEN** a TypeScript project renders with only Linux selected.
- **THEN** the Linux TypeScript job installs the locked dependencies and runs `just check`.

### TypeScript shared checks time out without waiting for input

- **WHEN** a TypeScript project renders with Linux selected.
- **THEN** the `depcruise` recipe invokes `bunx --no-install depcruise` without `--bun`.
- **AND** the `typescript` job times out after 20 minutes and its shared checks step after 15 minutes.
- **AND** the shared checks step closes standard input with `</dev/null` and uses GNU `timeout` to limit each recipe command to 300 seconds, with a 5-second grace period before forced termination.

### Browser testing is optional

- **WHEN** a TypeScript project enables `integration_e2e` on its own or with all other integrations.
- **THEN** the Playwright config, smoke test, pin, recipe and guide instructions render.
- **WHEN** a TypeScript project uses the new-copy default.
- **THEN** it omits these browser-testing contributions.

### Mutation testing is optional

- **WHEN** a TypeScript project enables `integration_mutation` on its own or with all other integrations.
- **THEN** the Stryker config, pin, recipe and guide instructions render.
- **WHEN** a TypeScript project uses the new-copy default.
- **THEN** it omits these mutation-testing contributions.

### TypeScript starter can be omitted

- **WHEN** a TypeScript project copies or updates with `skip_typescript_sample` true.
- **THEN** the template omits the sample source and unit test.
- **AND** an enabled Playwright smoke test runs independently of the sample source.
- **WHEN** a TypeScript project uses the default answer.
- **THEN** the starter source and its unit test render.

### Answer is yes

- **WHEN** `management_tools` is true.
- **THEN** `nix/packages.nix` includes the pinned SpecScore derivation and Beads from nixpkgs.
- **AND** the root justfile loads `.config/just/pm.just` from the project root with its recipes in the `pm` group.
- **AND** `docs/spec/` exists, `docs/` is the SpecScore project root, and `just pm validate` passes.
- **AND** Beads initializes with `--skip-agents`.

### Management recipes match the repository

- **WHEN** a project renders with management tools enabled.
- **THEN** its `pm.just` has the same contents as the source loaded by Scaffolder.
- **AND** `just --list pm` shows the same recipes, groups, and descriptions in both projects.

### Windows bootstrap on a private repository

- **WHEN** a freshly rendered private repository with Windows and management tools enabled runs its first pull request workflow.
- **THEN** the Windows job passes, with `just pm bootstrap` succeeding and `just pm ready` running immediately after it.
- **AND** checkout uses `persist-credentials: false`.
- **WHEN** the workflow renders with Windows enabled and management tools disabled.
- **THEN** the Windows job omits both management steps.

### Answer is no

- **WHEN** `management_tools` is false.
- **THEN** the project omits the management packages and the `pm` module.
- **AND** the check toolchain is unchanged.

### Old name gone

- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

### An existing project updates

- **WHEN** a project rendered with the `management` module and `management_tools` true updates without changing its answers.
- **THEN** Copier replaces `.config/just/management.just` with `.config/just/pm.just` without conflicts on a clean render.
- **AND** the `pm` module exposes the management recipes for Beads and SpecScore.

### Turn trackers off

- **WHEN** a project with management tools runs `copier update -d management_tools=false`.
- **THEN** the management entries leave the Nix package list, the REUSE annotations, and the check configuration.
- **AND** the check toolchain files stay.

### Tracker folders stay

- **WHEN** an update turns management off.
- **THEN** User files in `.beads/` and `docs/spec/` stay in the project.
- **AND** If you keep the files, add your own `REUSE.toml` entries to cover them.

### SpecScore index links resolve

- **WHEN** the workflow or `just links` runs Lychee in a rendered project.
- **THEN** Lychee loads `.config/text/lychee.toml`.
- **AND** with `management_tools` true, the config remaps the two exact Features Index and Ideas Index format URLs to their respective specification pages in the upstream repository.
- **AND** with `management_tools` false, the config has no remap entries.
- **AND** SpecScore keeps its canonical format URLs in the index READMEs.

SpecScore requires those URLs in the index frontmatter and footers, but the canonical routes return HTTP 404. Remove the remaps once SpecScore publishes or redirects both routes.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

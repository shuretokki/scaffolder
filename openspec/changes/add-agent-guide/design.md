## Context

`okf-rs init` writes agent files only when it runs without `--no-agent-files`, and the template turns that off.
No other file tells an agent what a rendered project offers.
Those facts already live in `copier.yml`, `devenv.nix`, `mise.toml`, the `justfile` and the workflows.

## Goals / Non-Goals

**Goals:**
- State each fact once, near the top of the repository.
- Render only what the answers enable.
- Catch drift between the guide and the project files with a test.

**Non-Goals:**
- Writing guides for one named agent.
- Holding skills, memory or personal rules.

## Decisions

### File name and format
Plain Markdown at the root, named `AGENTS.md`, holds the guide.
That name is the shared convention several agents read. It stays a pointer target for tools that expect another name.
Research on 2026-11-29 compared five candidates. Share figures come from a census of 7,370 repositories with 5,000 stars or more (Stride Research, 2026-09-27).
- **`AGENTS.md`.** Codex, Cursor, Copilot, Devin and Cline read it, and 25.3 percent of the census repositories hold one. Claude Code reads it since v2.1.277, but only when no `CLAUDE.md` exists.
- **`CLAUDE.md`.** Claude Code reads it, and Copilot reads a root copy. Of the census repositories, 19.2 percent hold one.
- **`.github/copilot-instructions.md`.** Copilot chat surfaces that skip `AGENTS.md` read it. Of the census repositories, 6.0 percent hold one.
- **`GEMINI.md`.** Gemini CLI reads it by default. Of the census repositories, 1.1 percent hold one.
- **Cursor rules.** Cursor deprecated `.cursorrules` and now suggests `AGENTS.md`. Of the census repositories, 2.4 percent hold Cursor rules.

`AGENTS.md` wins on adoption and on reach. Older Claude Code versions need a one-line `CLAUDE.md` that holds `@AGENTS.md`. Personal `CLAUDE.local.md` files switch off the `AGENTS.md` fallback.

### Sections
`AGENTS.md` carries sections 1 to 6 and the routing table. `.github/CONTRIBUTING.md` carries the longer rules named above.

1. Project summary from `project_name` and `description`.
2. Tools, grouped by route: devenv, and `mise` when `windows` is on.
3. Commands: `check`, `lint`, the tracker recipes, and the update command.
4. Workflow: branch names `type/short-topic`, Conventional Commits, one change per branch, squash merges, and the `lint` required check.
5. Tracker: `br` for tasks and `openspec` for changes, only with `tracker_tools`.
6. Languages: one short block per entry of `languages`.

### Where static rules live
Agents read a file only when they open it. Each rule therefore sits where its reader looks.
- **`AGENTS.md` holds a routing table.** Each line maps a task to its file. Adding a recipe points to `justfile`. Adding a package points to `devenv.nix`, and to `mise.toml` when `windows` is on. Agents that must pick the file first need this before they open anything.
- **Agents load `AGENTS.md` on their own.** They open `.github/CONTRIBUTING.md` only when a line in `AGENTS.md` sends them there. Each table line holds one rule, and the table ends with a link to the long file.
- **Comments in generated files hold the detail.** `devenv.nix`, `justfile` and `mise.toml` say how to extend themselves. Agents that edit the file read them at the moment they matter.
- **`.github/CONTRIBUTING.md` holds the shared prose.** The file exists and covers reports and pull requests. New text covers adding a recipe, adding a dependency per route, the cross-platform rules and the branch workflow. Humans and agents read it, and GitHub links it on pull requests.
- **Parts files fill per-answer blocks.** Files such as `parts/contributing/windows.md` and `parts/contributing/nuxt.md` are included by one Jinja line, as `parts/gitignore/*` is.
- **Tests enforce what prose cannot.** The drift test resolves every routed file and command.

Cross-platform rules for `.github/CONTRIBUTING.md` come from earlier findings.
- `just` on PowerShell cannot use `set positional-arguments`.
- Windows checkouts turn into CRLF. Keep `.gitattributes`.
- `mise` npm tools need mise 2026.11.3 or newer.
Python packages go through `uv` and Nuxt packages through `bun`. Nothing installs globally.

### Generation
Jinja conditionals write the guide, as `devenv.nix.jinja` does.
No script reads project files at render time, because copier cannot run one before the answers file exists.

### Drift check
One test renders every combination of `platforms`, `languages` and `tracker_tools`.
It extracts each backticked command from the guide and resolves it against the rendered `justfile`, `devenv.nix` and `mise.toml`.

### Refresh
`copier update` rewrites the guide.
Edits made by hand conflict like any other template file, and the README says so.

## Risks / Trade-offs

- Guides go stale when the project changes without an update. Drift tests cover the template only.
- Agents differ in which file they read. Whether to add a one-line pointer file stays an open question below.

## Open Questions

- None. Change `enforce-just` now renders `justfile` for every answer, and recipes belong in `just` for every project.

## Resolved Questions

- Pointer file: none. Recent Claude Code reads `AGENTS.md` when no `CLAUDE.md` exists. Decided by the owner on 2026-11-29.
- Scope: project facts only. Docs and comment style rules stay in each contributor's own config. Decided by the owner on 2026-11-29.

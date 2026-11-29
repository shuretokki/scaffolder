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
Research on 2026-11-29 compared five candidates:
- **`AGENTS.md`.** Codex, Cursor, Copilot, Devin, Cline and Antigravity read it. Claude Code reads it since v2.1.277, but only when no `CLAUDE.md` exists. A census of 7,370 repositories with 5,000 stars or more found it in 25.3 percent (Stride Research, 2026-09-27).
- **`CLAUDE.md`.** Found in 19.2 percent of those repositories. Claude Code reads it, and Copilot reads a root copy.
- **`.github/copilot-instructions.md`.** Found in 6.0 percent. It serves Copilot chat surfaces that skip `AGENTS.md`.
- **`GEMINI.md`.** Found in 1.1 percent. Gemini CLI reads it by default.
- **Cursor rules.** Found in 2.4 percent. Cursor deprecated `.cursorrules` and now suggests `AGENTS.md`.

`AGENTS.md` wins on adoption and on reach. A one-line `CLAUDE.md` holding `@AGENTS.md` joins the two for older Claude Code versions. A personal `CLAUDE.local.md` also switches off the `AGENTS.md` fallback.

### Sections
1. Project summary from `project_name` and `description`.
2. Tools, grouped by route: devenv, and `mise` when `windows` is on.
3. Commands: `check`, `lint`, the tracker recipes, and the update command.
4. Workflow: branch names `type/short-topic`, Conventional Commits, one change per branch, squash merges, and the `lint` required check.
5. Tracker: `br` for tasks and `openspec` for changes, only with `tracker_tools`.
6. Languages: one short block per entry of `languages`.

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

- Does the owner want a pointer file for agents that read another name?
- Does the guide also carry the docs and comment style rules, or only the project facts?

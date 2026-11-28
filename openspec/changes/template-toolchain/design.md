# Design

## Context

The root of this repository already holds a working toolchain.
Its `devenv.nix`, workflow and lint settings are proven here, so the template reuses them as the source.
`copier.yml` has four questions today, and none of them switches a tool.

## Goals / Non-Goals

**Goals:**
- Copy the proven toolchain into `template/` with project names as the only variables.
- Keep one switch for the tracker tools.

**Non-Goals:**
- No Windows job and no non-Nix route. The `roadmap` change owns them.
- No release-please, Renovate or SecretSpec. Each gets its own change.
- No per-language linters. The `languages` question keeps that job.

## Decisions

- **Always on for the check tools.** Every project needs them, so a question would only add noise.
  Alternative: one question per tool. That makes `copier update` paths multiply.
- **One `tracker_tools` question.** The three tools work as a set, and some projects want none.
  The default is yes, because rule 16 of the owner's guide asks for all three.
- **Render files from the root files.** Each `.jinja` file starts as a copy of the root file, then drops repository-specific lines.
  Upstream comments stay.
- **Initialize through copier tasks.** `br init` and `openspec init` run as `_tasks` inside `devenv shell`, guarded by `tracker_tools`.
  `okf-rs init --no-agent-files` writes `okf.toml` the same way.
- **Skills stay out of git.** `openspec init --tools claude` writes `.claude/`, which the owner's global ignore covers.
  The README note on regenerating it belongs to the `roadmap` README group.

## Risks / Trade-offs

- `okf-rs` has an x86_64 Linux build only. A rendered `devenv.nix` must guard it by system, or macOS users fail on enter.
- `_tasks` need `devenv` on the machine that renders. Without it, the task fails and the render stops.
- `REUSE.toml` needs license texts. A task runs `reuse download` for the chosen licenses.
- Root files and template copies can drift. Each later change to a root tool file must check its template copy.

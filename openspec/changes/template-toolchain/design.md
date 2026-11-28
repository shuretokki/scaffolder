# Design

## Context

This repository already holds a working toolchain at its root.
Its `devenv.nix`, workflow and lint settings are proven here. Reusing them as the template source keeps one working copy.
`copier.yml` has four questions today, and none of them switches a tool.

## Goals / Non-Goals

**Goals:**
- Copy the proven toolchain into `template/` with project names as the only variables.
- Keep one switch for the tracker tools.

**Non-Goals:**
- No Windows job and no non-Nix route. Change `roadmap` owns them.
- No release-please, Renovate or SecretSpec. Each gets its own change.
- No per-language linters. Question `languages` keeps that job.
- No test of the stock `flake.nix`. Devenv owns that file, and `nix develop` on it builds devenv from source (checked 2026-11-28).

## Decisions

- **Always on for the check tools.** Every project needs them. Asking would only add noise.
  Alternative: one question per tool. That makes `copier update` paths multiply.
- **One `tracker_tools` question.** The three tools work as a set, and some projects want none.
  Default is yes, because rule 16 of the owner's guide asks for all three.
- **Render files from the root files.** Each `.jinja` file starts as a copy of the root file, then drops repository-specific lines.
  Upstream comments stay.
- **Initialize through copier tasks.** `br init` and `openspec init` run as `_tasks` inside `devenv shell`, guarded by `tracker_tools`.
  `okf-rs init --no-agent-files` writes `okf.toml` the same way.
- **Prebuilt releases for `br` and `okf-rs`.** A rendered project has no lock file, and a source build of `beads_rust` got killed in a test.
  Release archives exist for Linux and macOS. `devenv.nix` fetches them by checksum.
  Alternative: the `beads_rust` flake input that rule 16 names. It builds from source on every new project.
- **Skills stay out of git.** `openspec init --tools claude` writes `.claude/`, which the owner's global ignore covers.
  Group 4 of `roadmap` holds the README note on regenerating it.

## Risks / Trade-offs

- `okf-rs` has no aarch64 Linux build. Its package entry applies only on systems that have an archive.
- Release archives pin a version. Each new release of either tool needs a new version and checksum in `devenv.nix`.
- `_tasks` need `devenv` on the machine that renders. Without it, the task fails and the render stops.
- `REUSE.toml` needs license texts. Render runs `reuse download` for the chosen licenses.
- Root files and template copies can drift. Each later change to a root tool file must check its template copy.

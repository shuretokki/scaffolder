## Why

The owner asked on 2026-11-29 for a plan to use the original beads (`bd`, Go) in place of `br`. The reasons to consider it are a two-way GitHub Issues sync, a maintained upstream, and a native Windows build.
Today `br` is frozen on SQLite and JSONL, has no sync, and overflows its stack on Windows while it creates the database.
This change only plans the switch. It starts no work until research closes the open questions in the design.

## What Changes

- Replace `br` with `bd` in the generated `devenv.nix`, `mise.toml`, the management module, the guide text and `REUSE.toml`.
- Move the stored data from `br` JSONL to `bd`, and keep the history.
- Keep `.beads/issues.jsonl` in git as the export file, and decide how `bd` syncs with the git remote.
- Add a recipe that runs `bd github sync` when the owner turns it on.
- Pass `--skip-agents` to `bd init`, so the guide stays the single agent file.
- Update the owner rule 16 in the global instructions, and note it in the findings.

## Capabilities

### New Capabilities
- `task-tracker`: names the task tool that rendered projects use and how it starts.

### Modified Capabilities
- None. The change `rename-tracker-to-management` renames the existing requirement first, and this change replaces its tool text after that.

## Impact

- Files: `template/devenv.nix.jinja`, `template/mise.toml.jinja`, `template/tracker.just.jinja` (or `management.just.jinja` after the rename), `copier.yml`, `devenv.nix`, `devenv.yaml`, `mise.toml`, `mise.lock` and tests.
- Existing `.beads` data in this repository and in Musubi needs a one-time import.
- `bd` stores data in Dolt, so the rendered `.gitignore` and `REUSE.toml` need new entries for the Dolt folder.
- This change must start after `rename-tracker-to-management` merges, because both touch the same module and answer.

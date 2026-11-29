## Context

Change `windows-route` added `justfile`, `tracker.just` and `mise.toml` as one Windows route.
`_exclude` hides all three unless `windows` is on, and hides `tracker.just` without the tracker.
Recipes are plain `just` files that run in `bash` and in PowerShell. None of them has a Windows-only part.
Only `drift` reads `mise.toml`.

## Decisions

- **One recipe home.** `justfile` holds every recipe. `devenv.nix` scripts hold none.
- **Render the file for every answer.** `windows` then decides only the `mise.toml` route and the Windows CI job.
- **Make `drift` conditional.** It compares installed tools with their `mise.toml` pins. Projects without `mise.toml` get no `drift` recipe.
- **Keep `tracker.just` tied to `tracker_tools` alone.** Its `br`, `openspec` and `okf-rs` recipes work on every platform.
- **Keep `mise` for Windows.** Nix has no native Windows build. Therefore `mise.toml` stays the tool route there.

## Risks / Trade-offs

- Existing Linux-only projects gain two files on update. Both are plain and unused until a contributor runs a recipe.
- Recipe `doctor` uses `require()` for each tool. It fails when a tool is missing, which is the intended signal.

## Open Questions

- None.

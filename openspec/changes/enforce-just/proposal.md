## Why

Projects keep their recipes in `just`, but the template renders `justfile` only when `windows` is on.
Linux-only projects get no recipe file, and agents have no single place to add one.
Rendering the file for every answer gives each project the same recipe home.

## What Changes

- Render `justfile` for every answer. Drop its `_exclude` entry from `copier.yml`.
- Render `tracker.just` whenever `tracker_tools` is on, even without `windows`.
- Keep the recipe `drift` and its `mise.toml` text only when `windows` is on, because only that route renders `mise.toml`.
- Confirm that `devenv.nix` installs `just` for every answer.
- Extend the render tests to every platform combination.
- State in the template spec that new recipes go to `justfile` and not to `devenv.nix` scripts.

## Capabilities

### New Capabilities
- `just-recipes`: every rendered project carries a `justfile` as the home of its recipes.

### Modified Capabilities
- None.

## Impact

- Files: `copier.yml`, `template/justfile.jinja`, `template/devenv.nix.jinja` and the tests under `tests/`.
- Linux-only projects gain `justfile` and, with the tracker, `tracker.just` on their next `copier update`.
- Change `add-agent-guide` names `justfile` as the recipe home, so this change merges first.
- Out of scope: removing `mise.toml` from the Windows route.

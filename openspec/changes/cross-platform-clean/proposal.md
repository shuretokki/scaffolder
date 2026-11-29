## Why

Recipe `clean` deletes `.devenv` and `.direnv` on Linux and macOS only.
Windows projects lost their `clean` recipe because devenv and direnv do not run there.
Language folders such as `.venv` and `.nuxt` stay in every project until a contributor deletes them by hand.

## What Changes

- Render one `clean` recipe for every project, with a version per operating system where needed.
- Delete `.devenv` and `.direnv` on Linux and macOS only.
- Delete the folders of each enabled language on every system.
- Keep the confirmation prompt, and list the folders in it.

## Capabilities

### New Capabilities
- `clean-recipe`: a project can delete its caches and build folders with one recipe.

### Modified Capabilities
- None.

## Impact

- Files: `template/justfile.jinja`, the repository `justfile`, and the render tests.
- Python adds `.venv`, `.pytest_cache` and `.ruff_cache`. Nuxt adds `.nuxt`, `.output` and `node_modules`.
- Out of scope: cache folders of tools that the project does not enable.

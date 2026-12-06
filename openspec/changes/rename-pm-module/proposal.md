## Why

The `management` module name makes common commands such as `just management close` long to type. See [issue #110](https://github.com/shuretokki/scaffolder/issues/110).

## What Changes

- **BREAKING** Rename the Just module and recipe group to `pm` in Scaffolder and rendered projects.
- Update command references in guides and CI.
- Keep the Copier answer `management_tools` and preserve every recipe and its help text.

## Capabilities

### Modified Capabilities

- `rendered-toolchain` loads the `pm` module when `management_tools` is enabled.

## Impact

- Existing projects receive the renamed module through `copier update` with their saved answers.
- Callers use `just pm` for project management recipes.
- Gitignore parts, devenv and tool versions are out of scope.

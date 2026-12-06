## Why

The Just modules sit beside the root justfile, the contributor image has a separate build script, and contributors must verify issue closures by hand. See [issue #107](https://github.com/shuretokki/scaffolder/issues/107).

## What Changes

- Move the management and agent modules under `.config/just/`.
- Move the contributor image build into `just image` on Linux and WSL.
- Add `just management close` to close issues, sync them when GitHub is configured, and verify their state.

## Capabilities

### New Capabilities

- `management-close` verifies closure in Beads and GitHub.
- `contributor-image-recipe` builds and loads the existing contributor image.

### Modified Capabilities

- `rendered-toolchain` loads optional modules from `.config/just/`.

## Impact

- Existing projects receive these changes through `copier update`.
- The root justfile stays the entry point for contributors.

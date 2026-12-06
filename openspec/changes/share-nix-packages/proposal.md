# Proposal

## Why

Separate package lists let the development shell and contributor image drift. The management setup also installs `okf-rs`, which the project no longer uses.

## What Changes

- Share the Nix package list between the shell and the image. Build the image with the pins in `flake.lock`.
- Build a non-root contributor image and provide `scripts/build-image` for hosts without Nix.
- **BREAKING** Rename the image output to `image` and remove `okf-rs`, its package pins, and the setup step that created `okf.toml`. Keep Beads and OpenSpec available through `management_tools`.

## Capabilities

### New Capabilities

None. This follows the pending `add-docker-development` change.

### Modified Capabilities

- `rendered-toolchain` defines where packages are listed and which management tools render.
- `docker-development` defines the shared package source and contributor runtime.

## Impact

The Scaffolder checkout, Copier renders and updates, contributor documentation, and template tests. See issue #100.

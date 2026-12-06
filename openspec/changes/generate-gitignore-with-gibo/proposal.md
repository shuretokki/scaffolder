# Generate Gitignore Parts with Gibo

## Why

The copied ignore fragments lack an upstream revision. Contributors need a repeatable way to refresh them and catch drift in CI.

## What Changes

- Generate the platform and language fragments from a pinned GitHub gitignore revision.
- Preserve the banners and place project-specific patterns below the upstream blocks.
- Add a TypeScript fragment for the future TypeScript module.
- Verify the generated files in CI.

## Capabilities

### New Capabilities

- `gitignore-generation` covers reproducible regeneration and drift checks for the template fragments.

## Impact

The change affects the contributor toolchain, the root justfile, the checks workflow, and the fragments under `parts/gitignore/`.

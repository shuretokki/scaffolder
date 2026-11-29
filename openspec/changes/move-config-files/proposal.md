# Proposal

## Why

A rendered project keeps many tool configs in its root. Each one adds clutter that readers must skip.

## What Changes

- Move the configs of `rumdl`, `typos`, `yamllint`, `gitleaks` and `mise` into `.config/`.
- Move `renovate.json` into `.github/`.
- Pass the new path to `typos`, `yamllint` and `gitleaks` in the justfile, the git hooks and the workflows. `rumdl`, `mise` and Renovate find their files without a flag.
- Leave `knope.toml`, `devenv.*`, `flake.nix`, `.envrc`, `REUSE.toml`, `justfile`, `.gitattributes` and `.gitignore` in the root, because those tools offer no other location.

## Capabilities

### New Capabilities
- `config-folder`: rendered projects keep tool configs in `.config/` and `.github/`.

### Modified Capabilities
- None.

## Impact

- Existing projects: `copier update` adds the new files and leaves the old ones, so owners delete the old root files by hand.
- The Windows job reads `.config/mise.toml`. Only CI shows whether `mise.lock` follows it.
- This repository keeps its own root configs.

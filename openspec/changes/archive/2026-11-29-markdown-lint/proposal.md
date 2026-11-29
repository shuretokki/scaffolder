## Why

Markdown files get no structure check in this repository or in rendered projects.
`lychee` checks links and `typos` checks spelling, but nothing flags heading jumps, mixed list markers or unlabeled code fences.

## What Changes

- Add `rumdl` to the check tools of the root `devenv.nix` and of `template/devenv.nix.jinja`.
- Add a `.rumdl.toml` to the root and to the template.
- Add a `rumdl` job to the root checks and to the rendered `checks.yml`.
- Add `rumdl` to the git hooks of both.

## Capabilities

### New Capabilities
- `markdown-structure-check`: every Markdown file passes `rumdl check`, locally and in CI.

### Modified Capabilities
- None. Change `template-toolchain` owns `rendered-toolchain`. This change builds after that one merges.

## Impact

- `devenv.nix`, `.rumdl.toml`, `.github/workflows/` and `REUSE.toml` at the root.
- `template/devenv.nix.jinja`, `template/.rumdl.toml` and `template/.github/workflows/checks.yml.jinja`.
- Group 4 of `roadmap` (the README) depends on this check.

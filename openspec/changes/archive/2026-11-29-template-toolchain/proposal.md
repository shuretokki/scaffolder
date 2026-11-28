# Proposal

## Why

Rendered projects get community files, a flake and git ignore rules, and nothing that checks them.
Tools that keep this repository clean sit at its root and never reach new projects.
Every project would repeat the same setup by hand.

## What Changes

- Render the check toolchain into every project: `devenv`, REUSE, `typos`, `yamllint`, `lychee`, `zizmor`, `pinact`, `actionlint`, git hooks and a checks workflow.
- Add a `tracker_tools` question, default yes, that renders `openspec`, `br` and `okf-rs` with their devenv wiring.
- Add a `copyright_holder` question for `REUSE.toml`.
- Keep `copier update` working when `tracker_tools` changes.

## Capabilities

### New Capabilities

- `rendered-toolchain`: which tool files a rendered project carries and how each copier answer switches them.

### Modified Capabilities

None.

## Impact

- `copier.yml` gains two questions.
- `template/` gains `devenv.nix`, `devenv.yaml`, `.envrc`, `.typos.toml`, `.yamllint.yaml`, `REUSE.toml` and `.github/workflows/checks.yml`.
- `flake.nix` and the root files of this repository stay as they are.
- Group 5 of `roadmap`, for `learn-github-actions`, depends on this change.

## Why

The `br` license adds a rider that bars OpenAI, Anthropic and anyone acting for them. The original beads tracker (`bd`, Go, MIT license) has no such rider, and nixpkgs ships it as `beads` 1.3.2. The owner decided on 2026-12-01 to switch everywhere.
This change replaces the research plan `switch-to-beads-go`, because the decision is made and the gate tasks no longer apply.

## What Changes

- Replace `br` with `bd` in this repository: `devenv.nix`, `devenv.yaml`, `mise.toml`, `mise.lock`, `justfile`, `management.just` and the README.
- Replace `br` with `bd` in the template: `devenv.nix.jinja`, `management.just.jinja`, `.config/mise.toml.jinja`, `justfile.jinja`, `copier.yml` and the contributing guide.
- Install `bd` from nixpkgs (`pkgs.beads`) instead of a pinned `br` release archive.
- Pin `bd` for Windows through `mise` as `github:gastownhall/beads`.
- Run `bd init --skip-agents --skip-hooks` and enable the JSONL export, because hooks and checks read `.beads/issues.jsonl`.
- Migrate this repository's issues from `br` JSONL to `bd`, and compare issue and dependency counts.

## Capabilities

### New Capabilities
- None.

### Modified Capabilities
- `backlog-in-br`: the requirement names `bd` commands in place of `br` commands.
- `rendered-toolchain`: management tools render `bd` from nixpkgs in place of a `br` archive.

## Impact

- Files: `devenv.nix`, `devenv.yaml`, `devenv.lock`, `mise.toml`, `mise.lock`, `justfile`, `management.just`, `README.md`, `copier.yml`, and the `template/` files that name `br`.
- `.beads/` changes storage to an embedded Dolt database. Git ignores it, and `.beads/issues.jsonl` stays as the export.
- Projects rendered earlier keep `br` data until their owner runs the same migration.

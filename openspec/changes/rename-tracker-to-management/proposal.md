## Why

Name `tracker` describes `br` only. Answer `tracker_tools` also switches on `openspec` and `okf-rs`, which hold specs and a code knowledge base.
Only Musubi uses this answer today, so the rename costs least now. Owner request of 2026-11-29: use `management`.

## What Changes

- Rename copier answer `tracker_tools` to `management_tools`.
- Rename module `tracker.just` to `management.just`, and commands `just tracker ...` to `just management ...`.
- Rename recipe group `tracker` to `management` in the root `justfile` and the module.
- Rename the CI step and the conditionals in `devenv.nix.jinja`, `REUSE.toml.jinja`, `checks.yml.jinja` and the contributing file.
- Rename section "Tracker" of the contributing file to "Management".
- Rename `tests/test_tracker_off.py` and the answer key in the tests.
- Update the two main specs that name `tracker_tools`.

## Capabilities

### New Capabilities
- None.

### Modified Capabilities
- `rendered-toolchain`: the answer is `management_tools`.
- `template-update-tests`: the switch test names `management_tools`.

## Impact

- Files: `copier.yml`, `justfile`, `tracker.just`, six template files, four test files and two main specs.
- Projects with `tracker_tools` in `.copier-answers.yml` fall back to the default after `copier update`. That default is on.
- Projects that turned the answer off must answer `management_tools=false` once. Only Musubi has an answers file today.
- Archived changes and other open changes keep the old name, because they record history.
- Work starts after `add-agent-guide` merges, because that change adds more `tracker` text.

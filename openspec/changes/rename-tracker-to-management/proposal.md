## Why

Name `tracker` covers only `br`. The answer also switches on `openspec` and `okf-rs`, which hold specs and a code knowledge base.
Names must match behavior before the answer reaches more projects. Only Musubi uses it today.
The owner asked on 2026-11-29 for the rename to `management`.

## What Changes

- Rename the copier answer `tracker_tools` to `management_tools`.
- Rename the module `tracker.just` to `management.just`, and the commands `just tracker ...` to `just management ...`.
- Rename the recipe group `tracker` to `management` in the root `justfile` and the module.
- Rename the CI step and the conditionals in `devenv.nix.jinja`, `REUSE.toml.jinja`, `checks.yml.jinja` and the contributing file.
- Rename the "Tracker" section of the contributing file to "Management".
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
- Archived and other open changes keep the old name, because they record history.
- This change waits for `add-agent-guide` to merge, because that change adds more `tracker` text.

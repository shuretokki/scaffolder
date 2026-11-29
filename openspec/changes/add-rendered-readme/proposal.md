## Why

Rendered projects hold community files and an agent guide but no README. Contributors who open a fresh repository see no description, no setup steps and no licence note.
This repository README already follows the upstream standard-readme template. Rendered projects can start from the same template and fill it with the copier answers.

## What Changes

- Add `template/README.md.jinja`, copied from the upstream standard-readme minimal template with three values filled from the answers.
- Render the file once. Copier keeps an existing README on update through `_skip_if_exists`.
- Annotate `README.md` in `template/REUSE.toml.jinja`.
- Add tests that check the render, the lint result and the update behaviour.
- Write the text in the GOV.UK style.

## Capabilities

### New Capabilities
- `rendered-readme`: states what the generated README holds and when copier replaces it.

### Modified Capabilities
- None.

## Impact

- Files: `template/README.md.jinja`, `template/REUSE.toml.jinja`, `copier.yml` and one new test file.
- Existing projects receive the file on their next update unless they already have a README.
- Upstream limits the short description to 120 characters, and the `description` answer fills it.

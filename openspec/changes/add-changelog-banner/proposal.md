## Why

`CHANGELOG.md` starts with the first release heading. Readers get no title and no note on how the file is written.
`template/.github/SECURITY.md` ends with a maintainer step that has no use in a public policy file.

## What Changes

- Add a title and a short introduction above the first release heading of `CHANGELOG.md`.
- Keep Knope heading format, `## x.x.x (yyyy-mm-dd)`, because Knope has no setting to remove the date.
- Remove the `Maintainers` section from `template/.github/SECURITY.md`.
- Add a README setup step for private vulnerability reporting to issue `sc-l83`.

## Capabilities

### New Capabilities
- `changelog-banner`: the changelog opens with a title and an introduction, and releases keep adding versions below them.

### Modified Capabilities
- None.

## Impact

- `CHANGELOG.md` gains four lines at the top.
- `template/.github/SECURITY.md` loses one section.
- Rendered projects carry no maintainer instruction in their security policy.

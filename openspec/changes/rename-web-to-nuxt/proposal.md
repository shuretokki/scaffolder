# Proposal

## Why

The `languages` choice `web` suggests any web stack. It adds Nuxt and bun only. Names must match behavior before more web choices arrive, such as a plain Vue or an Astro stack.
The owner raised this on 2026-11-29, one day after the choice shipped in PR #38.

## What Changes

- Rename the `languages` value `web` to `nuxt`, with the label `Nuxt (bun)`.
- Rename `parts/gitignore/web.gitignore` and `parts/gitattributes/web.gitattributes` to `nuxt.*`.
- Change every `'web' in languages` test in `template/` to `'nuxt' in languages`.
- Rename the CI job `web` to `nuxt` and its step text.
- Rename the test file and its constants to match.
- Update the main spec so its requirements name `nuxt`.

## Capabilities

### New Capabilities
- None.

### Modified Capabilities
- `web-language`: requirements name the value `nuxt` instead of `web`.

## Impact

- Files: `copier.yml`, two parts files, six template files and `tests/test_web_language.py`.
- Projects rendered with `languages=[web]` hold an invalid answer after this change. Only Musubi used it, and Musubi has no commit yet. No migration is planned.
- The job id `nuxt` replaces `web`. A project that listed `web` as a required check must list `nuxt` after its next update.
- Archived changes keep the old name, because the archive records history.

## Context

Knope appends the UTC date to each version title and offers no setting to change it. Its documentation says the title combines the version and the date.
Text above that heading stays, because Knope inserts a new version before the first heading that parses as a semantic version.

## Decisions

- **Keep the Knope date.** Owner chose on 2026-11-29 to accept the heading format. Alternative: strip the date with a `sed` step in `prepare-release`. That step is untested and may change the GitHub release title.
- **Banner text.** One title, `# Changelog`, and two sentences. They say the file lists notable changes and that versions follow Semantic Versioning.
- **No SPDX lines.** `REUSE.toml` already annotates `CHANGELOG.md`.
- **Move the Private reporting step to the README.** The step needs a manual update once the setting is on. Issue `sc-l83` carries it as a note until the README exists.

## Risks / Trade-offs

- First release with the banner is untested. Its next release pull request proves it.
- Evidence: the Knope changelog starts with `# Changelog` and an introduction, then lists versions. Its first release with the banner is the real test.

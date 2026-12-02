# Proposal

## Why

Platform, language, and integration conditions share several large templates. Grouping them by feature gives future additions a clear home without changing how projects update.

## What Changes

- Separate the common render logic from platform, language, and integration fragments.
- Keep one Copier entry point, answer file, and release stream.
- Keep existing answers, defaults, output paths, and copy and update behavior.
- Leave Docker support to `add-docker-development`. Independent templates and release streams are out of scope.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This refactor preserves existing behavior.

## Impact

Copier configuration, shared fragments, rendered source files, and render and update tests.

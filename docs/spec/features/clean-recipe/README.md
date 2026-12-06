---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Clean recipe

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/clean-recipe?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/clean-recipe?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/clean-recipe?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/clean-recipe?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Projects remove caches and build folders with one `just clean` run.

## Problem

Projects delete caches and build folders with one `just clean` run.

## Behavior

### Clean follows the platform

Recipe `clean` SHALL delete `.direnv` on each supported system.

### Clean follows the languages

Recipe `clean` SHALL delete the folders of each enabled language on every system.

## Acceptance Criteria

### Linux project

- **WHEN** a contributor runs `just clean` on Linux and confirms.
- **THEN** `.direnv` is gone.

### Windows project without languages

- **WHEN** a project renders with `windows` and no language.
- **THEN** `clean` offers to remove `.direnv`.

### Nuxt project

- **WHEN** a project renders with `nuxt` in `languages`.
- **THEN** `clean` lists `.nuxt`, `.output` and `node_modules` in its prompt.

### Python project

- **WHEN** a project renders with `python` in `languages`.
- **THEN** `clean` lists `.venv`, `.pytest_cache` and `.ruff_cache` in its prompt.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

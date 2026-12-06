---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Changelog banner

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/changelog-banner?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/changelog-banner?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/changelog-banner?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/changelog-banner?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

The changelog introduces the project before its release notes, and the security policy gives readers reporting steps.

## Problem

This changelog explains itself, and the security policy holds only reader steps.

## Behavior

### Changelog opens with a banner

`CHANGELOG.md` SHALL start with a title and an introduction before the first release heading.

### Security policy holds reader steps only

`template/.github/SECURITY.md` SHALL contain no maintainer setup step.

## Acceptance Criteria

### Release after the banner

- **WHEN** Knope prepares a release.
- **THEN** it inserts the new version before the first version heading and below the banner.

### Rendered project

- **WHEN** a project renders.
- **THEN** `.github/SECURITY.md` has no `Maintainers` section.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

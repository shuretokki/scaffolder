# changelog-banner Specification

## Purpose
This changelog explains itself, and the security policy holds only reader steps.

## Requirements

### Requirement: Changelog opens with a banner
`CHANGELOG.md` SHALL start with a title and an introduction before the first release heading.

#### Scenario: Release after the banner
- **WHEN** Knope prepares a release.
- **THEN** it inserts the new version before the first version heading and below the banner.

### Requirement: Security policy holds reader steps only
`template/.github/SECURITY.md` SHALL contain no maintainer setup step.

#### Scenario: Rendered project
- **WHEN** a project renders.
- **THEN** `.github/SECURITY.md` has no `Maintainers` section.

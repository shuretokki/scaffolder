# Spec Delta

## Purpose

Releases come from a reviewed pull request, and a merge creates the tag and the GitHub release.

## ADDED Requirements

### Requirement: One release pull request
Knope SHALL keep one release pull request open on the `release` branch after each push to `main`. That pull request SHALL change the changelog and the version file.

#### Scenario: Feature commit merges
- **WHEN** a commit of type `feat` merges to `main`.
- **THEN** the release pull request lists that commit under Features.
- **AND** the version file holds the next version.

### Requirement: Merge creates the release
Merging the release pull request SHALL create a git tag and a GitHub release with the changelog entry.

#### Scenario: Release pull request merges
- **WHEN** the release pull request merges.
- **THEN** a tag and a GitHub release exist for the new version.

### Requirement: Change files carry tracker ids
Each file in `.changeset/` SHALL reach the changelog with its header and body. Its body MAY name a `br` id and an archived change.

#### Scenario: Change file merges
- **WHEN** a pull request adds a file to `.changeset/`.
- **THEN** the next release pull request prints its header and body under the matching heading.

### Requirement: Rendered projects can opt in
Template users SHALL receive the release files through a copier question that defaults to no, because the files need a GitHub App.

#### Scenario: Project answers no
- **WHEN** the owner keeps the default of the `release` question.
- **THEN** the rendered project holds no `knope.toml`, no `version.txt` and no release workflows.

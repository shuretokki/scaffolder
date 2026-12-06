# Gitignore Generation

## Purpose

Give contributors a reproducible source for Gitignore fragments and a way to detect drift before release.

## ADDED Requirements

### Requirement: Reproducible Gitignore fragments

The repository SHALL generate its platform and language ignore fragments from a fixed upstream commit and record that commit in each fragment.

#### Scenario: Regenerate the parts on Windows

- **WHEN** a contributor runs the Gitignore recipe twice in the pinned tool environment
- **THEN** both runs produce the same bytes and preserve the existing banners and project-specific patterns

#### Scenario: Check for drift in CI

- **WHEN** a checked-in fragment differs from the expected output
- **THEN** the CI drift check fails and identifies the fragment without rewriting it

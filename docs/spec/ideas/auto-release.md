---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: Release automatically after lint passes

**Status:** Approved
**Date:** 2026-12-07
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we publish each releasable change automatically while keeping `lint` required on `main`?

## Context

<!-- Triggering observation, related specs, prior art. -->

This public repository runs `checks`, `windows`, `update-tests` and `renovate`. GitHub requires `lint` for merges into `main`.

## Recommended Direction

<!-- 2–3 paragraphs: what and why, over the alternatives. -->

Knope opens or updates a release pull request. `prepare-release` uses its GitHub App token to arrange a squash merge. Each release pull request merges automatically after `lint` passes. `release` then tags and publishes, and Knope keeps its changelog format. If Knope reports `releases::no_release`, `prepare-release` exits successfully.

A private copy may disable those workflows to save Actions minutes, in which case its `main` requires no status check.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Keep merging release pull requests by hand. Each release waits for someone to notice the pull request.
- Tag on every push, as some desktop apps do. It skips the changelog review that the release pull request gives.

## MVP Scope

<!-- The single job the MVP nails. Timeboxed, not feature-listed. -->

A merge of a `feat` or `fix` change to `main` produces a tagged GitHub release with no manual step.

## Not Doing (and Why)

- Release batching — each releasable merge ships on its own.
- Local-only validation — hosted `lint` gates merges into `main`.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | A merge made with the App token starts `release`. | Merge a `fix` change and see a new tag. |
| Must-be-true | Merges without releasable changes open no release pull request. | Merge a `docs` change and see no release pull request. |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** none
- **Dependencies:** none

## Open Questions

None at this time.

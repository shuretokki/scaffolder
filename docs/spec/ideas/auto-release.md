---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: Release automatically while the repository is private

**Status:** Approved
**Date:** 2026-12-07
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we publish each releasable change without spending private Actions minutes on checks that already run locally?

## Context

<!-- Triggering observation, related specs, prior art. -->

knope opens a release pull request after every push to `main` that holds a `feat` or `fix` change, and a person merges it by hand. The repository is private, so each check run uses the account's included minutes, and contributors already run `just check` before they push.

## Recommended Direction

<!-- 2–3 paragraphs: what and why, over the alternatives. -->

`prepare-release` enables auto-merge with a squash on the release pull request right after knope opens or refreshes it, with the same App token, so it merges once any required checks pass. A push without releasable commits ends the job successfully, because knope reports `releases::no_release`. `release` then tags and publishes as before, and the changelog keeps knope's format.

While the repository is private, `checks`, `windows`, `update-tests` and `renovate` stay disabled, and `main` requires no status check. Once the repository is public, they are enabled again and `lint` becomes a required check.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Keep merging release pull requests by hand. Each release waits for someone to notice the pull request.
- Tag on every push, as some desktop apps do. It skips the changelog review that the release pull request gives.

## MVP Scope

<!-- The single job the MVP nails. Timeboxed, not feature-listed. -->

A merge of a `feat` or `fix` change to `main` produces a tagged GitHub release with no manual step.

## Not Doing (and Why)

- Release batching — each releasable merge ships on its own.
- Hosted checks while private — `just check` runs locally before each push.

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

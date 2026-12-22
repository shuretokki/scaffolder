---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: Scope release push credentials to Knope

**Status:** Approved
**Date:** 2026-12-10
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we authenticate release branch pushes without storing the GitHub App token in Git configuration?

## Context

Issue #168 covers both the scaffolder release workflow and its Copier template. Each workflow stores a token-bearing URL in the checkout Git configuration.

## Recommended Direction

Keep the checkout origin URL intact. Pass a repository-scoped HTTP authorization header as temporary Git configuration to Knope, which pushes the release branch and opens the pull request.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Checkout credential persistence makes the token available to later steps.
- A custom push script adds another entry point to the repository and generated projects.

## MVP Scope

Update both prepare-release workflows. Preserve their existing release and merge behavior. Render the workflow in a regression test and check checkout credentials, the push configuration, and the absence of commands that rewrite the origin URL.

## Not Doing (and Why)

- Changing how release pull requests merge — existing workflows own that behavior.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | Git reads the authorization header from the command environment. | Probe the matching repository URL with a test value and check that the local Git configuration stays clean. |
| Must-be-true | Generated workflows keep the checkout URL free of credentials. | Render a project with releases enabled and inspect its workflow. |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** none
- **Dependencies:** none

## Open Questions

None at this time.

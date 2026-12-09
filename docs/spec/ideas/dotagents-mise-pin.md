---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: Pin dotagents in mise for Windows

**Status:** Approved
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we give Windows contributors a pinned dotagents for the agent setup without Nix?

## Context

<!-- Triggering observation, related specs, prior art. -->

The agent setup installs dotagents from nixpkgs only, so Windows contributors without Nix have no pinned copy. On Windows with mise 2026.10.17, `npm:@sentry/dotagents@3.5.0` installs in seconds and runs `--project init`, `add`, `install` and `list`. The unscoped npm package `dotagents` is unrelated. [GitHub issue #104](https://github.com/shuretokki/scaffolder/issues/104)

## Recommended Direction

<!-- 2–3 paragraphs: what and why, over the alternatives. -->

The agents module adds `"npm:@sentry/dotagents" = "3.5.0"` to the rendered `.config/mise.toml`, which exists only when Windows is selected. Renovate then sees the pin like the other mise tools.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Document a manual `npm install -g`. It leaves the version unpinned and outside Renovate.
- Run it through `bunx` in the recipes. Every call would resolve the package again, and the version would live in recipes.

## MVP Scope

<!-- The single job the MVP nails. Timeboxed, not feature-listed. -->

A render with agent setup and Windows pins dotagents in mise, and one without agent setup does not.

## Not Doing (and Why)

- Pinning dotagents for Linux-only renders, which get it from nixpkgs

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | mise installs the scoped npm package on Windows | Run `mise exec npm:@sentry/dotagents@3.5.0 -- dotagents --version` |
| Should-be-true | The pin renders only with agent setup and Windows | Run `tests/test_agent_setup.py` |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** none
- **Dependencies:** none

## Open Questions

None at this time.

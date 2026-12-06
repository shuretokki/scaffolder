---
format: https://specscore.md/idea-specification
status: Draft
---

# Idea: Use SpecScore under docs

**Status:** Draft
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we keep specifications under `docs/` in Scaffolder and its rendered projects?

## Context

OpenSpec requires a top-level openspec/ directory. GitHub issue #102 selects SpecScore and uses Meadow Ridge Portfolio as the reference.

## Recommended Direction

Pin SpecScore for mise and Nix. Ship the docs/ project with the management module and map the pm recipes to SpecScore. Sync skills to a project-local directory.

## Alternatives Considered

Keeping OpenSpec would keep specs in a root `openspec/` directory. Leaving the choice to each project would require contributors to maintain separate toolchains.

## MVP Scope

Convert the nine living specs and retain pending work as ideas. Check a management-enabled render and update a project that used OpenSpec.

## Not Doing (and Why)

- Dotagents — issue #104 tracks that integration separately.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | Fresh renders validate with the SpecScore project rooted at `docs/`. | Run `just pm validate` in a management-enabled render. |
| Must-be-true | Skills stay in the checkout. | Run `just pm skills --harness claude` and inspect the output directory. |
| Must-be-true | Updates preserve project-authored specs. | Run `copier update` against a checkout with OpenSpec data. |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** [Rendered toolchain](../features/rendered-toolchain/README.md) and [Template update tests](../features/template-update-tests/README.md)
- **Dependencies:** none

## Open Questions

None at this time.

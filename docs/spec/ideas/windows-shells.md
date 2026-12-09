---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: Fix native Windows setup and checks

**Status:** Approved
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we make generated Just recipes, Git hooks, and fresh-clone checks work on native Windows with the pinned tools?

## Context

Imported Just modules fall back to `sh` on native Windows because they do not inherit the root shell setting. Generated Git hooks also run outside the mise environment when invoked from Git. See [#88](https://github.com/shuretokki/scaffolder/issues/88).

Windows CI lists ready Beads issues before a fresh checkout has rebuilt its local database. See [#90](https://github.com/shuretokki/scaffolder/issues/90).

## Recommended Direction

Match the root `justfile` Windows shell in each imported module. When Windows is selected in Copier, write hook shims that invoke prek through mise if it is on `PATH`. Otherwise, invoke prek directly. Renders without Windows keep the direct prek commands.

Add `just pm bootstrap` immediately before `just pm ready` in the management steps of the Windows job. In the contributor guide, state the PowerShell 7 prerequisite and show the bootstrap and ready sequence for a fresh clone.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Set a shell override on each command line. That would require contributors and CI to repeat the override for each module call.
- Require contributors to run Git inside mise. Commits from editors and other Git clients would still depend on their inherited environment.

## MVP Scope

Render projects with and without Windows and management tools. Check the module shell settings, installed hook contents, management step order, and contributor instructions.

## Not Doing (and Why)

- Git LFS hook chaining and local prek configuration — tracked separately in #128
- Release workflows and Scaffolder CI — the change applies to generated projects

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | Imported modules declare the root Windows shell | Compare the shell settings in a render with all modules enabled |
| Must-be-true | Hook shims use mise when available in Windows-enabled renders and fall back to prek | Check the installed hook commands for Windows, Linux, and mixed renders |
| Must-be-true | Windows CI and the contributor guide bootstrap before listing issues | Check the rendered job steps and guide with management tools on and off |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** [Rendered toolchain](../features/rendered-toolchain/README.md)
- **Dependencies:** none

## Open Questions

None at this time.

---
format: https://specscore.md/idea-specification
status: In Review
---

# Idea: Add Typst Language

**Status:** In Review
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we give Typst projects a compiler, formatter, linter, and bibliography workflow?

## Context

The Typst proposal merged in PR #31. The language still has no module on main.

## Recommended Direction

Add an opt-in Typst language module with Typst, typstyle, Tinymist, and bibtex-tidy. Add CI and update tests, and evaluate the proposed DOI-to-BibTeX recipe.

## Alternatives Considered

Per-project setup lets each team choose its own tools. An opt-in module gives document projects a shared starting point and update path.

## MVP Scope

Render, lint, and compile sample documents. Verify that Copier can add and remove the language.

## Not Doing (and Why)

- Other languages — keep their setup independent.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | The toolchain compiles a document with a bibliography. | Run the workflow on a rendered sample. |

## SpecScore Integration

- **New Features this would create:** Typst language module
- **Existing Features affected:** none
- **Dependencies:** none

## Open Questions

Which DOI-to-BibTeX tool works with the supported toolchains?

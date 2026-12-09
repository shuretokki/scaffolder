---
format: https://specscore.md/idea-specification
status: In Review
---

# Idea: Issue Triage

**Status:** In Review
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

How might we turn accepted outside requests into tracked work?

## Context

The triage proposal merged in PR #15. The acceptance workflow remains unimplemented. The `just pm triage` recipe now pulls every GitHub issue into Beads, keeping local state. Accepting, declining and reviewing requests remain open.

## Recommended Direction

Review requests in GitHub, mirror accepted requests in Beads using their GitHub references, and write a linked SpecScore idea for work that needs design.

## Alternatives Considered

Review GitHub requests by hand before mirroring them. Mirror every incoming request only if maintainers want to track unreviewed work in Beads too.

## MVP Scope

Define the triage, accepted, and declined states. Map accepted requests to Beads, add an issue form, and surface accepted requests that lack a Beads entry.

## Not Doing (and Why)

- Automatic acceptance — the maintainer decides which requests to take on.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | Each accepted request has one Beads issue. | Run triage twice against a scratch repository and check the external references. |

## SpecScore Integration

- **New Features this would create:** Issue triage workflow
- **Existing Features affected:** none
- **Dependencies:** none

## Open Questions

Where should the reminder for unmapped requests run?

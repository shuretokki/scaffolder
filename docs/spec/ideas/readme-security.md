---
format: https://specscore.md/idea-specification
status: Approved
---

# Idea: README and security policy refresh

**Status:** Approved
**Date:** 2026-12-06
**Owner:** shuretokki
**Promotes To:** —
**Supersedes:** —
**Related Ideas:** —

## Problem Statement

<!-- One "How Might We…" sentence framing the problem. -->

How might we give rendered projects a private reporting route and catch Markdown problems before CI?

## Context

<!-- Triggering observation, related specs, prior art. -->

GitHub offers private vulnerability reporting only for public repositories. The rendered security policy needs a contact for reporters who cannot use GitHub's form.
Scaffolder's CI already runs rumdl, and the README needs to cover the Docker and release options as well as the move from devenv to the Nix flake.

## Recommended Direction

<!-- 2–3 paragraphs: what and why, over the alternatives. -->

Document the security checks that ship with the template and show when to enable GitHub's reporting form. Use the existing `conduct_contact` answer as the private reporting fallback.

Run rumdl in `just check` with the same configuration as CI. Pin the Windows tool to the version the template tests use.

## Alternatives Considered

<!-- 2–3 directions that lost, and why each lost. -->

- Add a separate security contact question. The existing contact can already receive reports privately.
- Leave Markdown linting to CI. Contributors would have to wait for CI to see errors they could catch locally.

## MVP Scope

<!-- The single job the MVP nails. Timeboxed, not feature-listed. -->

Refresh the README and rendered security policy in one change, with a rendering test for the fallback and rumdl in the local checks.

## Not Doing (and Why)

- Changes to rendered check recipes — the new rumdl recipe serves the Scaffolder checkout.

## Key Assumptions to Validate

| Tier | Assumption | How to validate |
|------|------------|-----------------|
| Must-be-true | The security policy renders an email address or contact link. | Render both answers in the template suite. |
| Must-be-true | The rumdl pin works on native Windows. | Install it with mise and run `just check`. |

## SpecScore Integration

- **New Features this would create:** none
- **Existing Features affected:** [Community health files](../features/community-health-files/README.md) and [Markdown structure check](../features/markdown-structure-check/README.md)
- **Dependencies:** none

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/idea-specification>

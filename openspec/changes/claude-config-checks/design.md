# Design

## Context

Repository `.claude` holds hooks, settings and the global guide.
It has auto-merge on (set 2026-11-28) and no workflows or required checks.

## Goals / Non-Goals

**Goals:**
- Check spelling and workflow safety on every pull request.
- Let auto-merge queue.

**Non-Goals:**
- No hook unit tests. Hook tests can come in a later change.
- No `reuse` check. This repository stays private and holds personal settings.

## Decisions

- **Reuse the scaffolder workflow.** Copy the `typos` and `zizmor` jobs from `template/.github/workflows/checks.yml.jinja`. Pinned SHAs then stay in one place.
- **Two required checks.** Job ids are `typos` and `zizmor`. GitHub accepts a name only after it has run once. Protection therefore comes last.
- **`typos` config excludes hook word lists.** Hooks hold phrases such as "didn't" on purpose.

## Risks / Trade-offs

- `typos` may flag the regexes in the hook files. Add an exclude only for a real false positive.
- Required checks block an urgent fix until they pass. Admins are not enforced. The owner can still bypass.

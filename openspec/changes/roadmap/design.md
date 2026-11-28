# Design

## Context

Both trackers are already in the repository. `openspec` holds the why and the what. `br` holds the status of each item.
No command links the two, but `br create` and `br update` accept `--external-ref`.

## Goals / Non-Goals

**Goals:**
- Keep one ordered list of the open work.
- Let a check find a task group that has no issue.

**Non-Goals:**
- Small fixes stay in `br` alone and need no change.
- This change does not build the items. Each item gets its own change when it touches the template or CI.

## Decisions

- **One issue per task group.** Its title is `roadmap: <group>`, so a hook can match it by text.
  Alternative: one issue per task. That doubles the bookkeeping for items that take one session.
- **Order by dependency, then by risk.** Tests of `copier update` come first, because the later items change the template and need that safety net.
- **Link through `--external-ref`.** It needs no new tool and shows in `br show`.

## Risks / Trade-offs

- A retitled issue loses its old wording → the description keeps the full original text.
- The order can go stale → archive the change when the last group closes.

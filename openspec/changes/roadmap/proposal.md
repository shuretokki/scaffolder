# Proposal

## Why

The backlog sits in `br` as five issues with priorities only.
Their order, and the reason for it, lives in chat notes that the next session cannot see.
Writing the order once in a change keeps the plan next to the code and lets a hook check it.

## What Changes

- Add this change as the plan for the five open backlog items.
- Give each task group one `br` issue titled `roadmap: <group>`, with `--external-ref openspec/changes/roadmap#<n>`.
- Retitle the existing issues to that form, so no duplicate issues appear.

## Capabilities

- New capability `backlog-order`: how the backlog is ordered and how each item links to its tracker issue.
- No existing capability changes.

## Impact

- `.beads/issues.jsonl` changes: five titles and their external references.
- The `tracker-guard` hook reads the task groups and reports a group with no matching issue.
- No template or CI file changes.

---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Backlog in Beads

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/backlog-in-br?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/backlog-in-br?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/backlog-in-br?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/backlog-in-br?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Beads keeps open tasks in priority order and tracks their dependencies.

## Problem

Contributors need one place to see which tasks to start and which tasks depend on unfinished work.

## Behavior

### Order lives in Beads

Each open backlog item SHALL be a `bd` issue with a priority. Any item that must wait for another SHALL carry a `bd dep` edge to it.

### No standing roadmap change

The backlog SHALL live in Beads. Specs describe changes and behaviors.

## Acceptance Criteria

### Item waits on another

- **WHEN** the README needs the Windows route first.
- **THEN** the README issue depends on the Windows issue.
- **AND** `bd ready` hides the README issue until the Windows issue closes.

### Owner reorders

- **WHEN** the owner changes a priority or an edge.
- **THEN** `bd ready` shows the new order.
- **AND** no issue is created twice.

### Roadmap change archived

- **WHEN** someone records the order of upcoming work.
- **THEN** the order is recorded as priorities and dependencies in Beads.
- **AND** no hook requires an issue titled `roadmap: <group>`.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

# Spec Delta

## Purpose

Open work has one written order, and each item links to its tracker issue.

## ADDED Requirements

### Requirement: Task groups link to issues
Each top-level task group in the `roadmap` change SHALL have a `br` issue titled `roadmap: <group>` that carries `--external-ref openspec/changes/roadmap#<n>`.

#### Scenario: Group has an issue
- **WHEN** a group named `Write the README` exists in `tasks.md`.
- **THEN** `br` lists an issue titled `roadmap: Write the README`.
- **AND** its external reference names the change.

#### Scenario: Group has no issue
- **WHEN** a group exists with no matching issue.
- **THEN** the tracker check reports the group by name.
- **AND** the turn does not end until an issue exists.

### Requirement: Work follows the written order
Contributors SHALL start a group only after the groups above it are closed, unless the owner changes the order in this change.

#### Scenario: Owner reorders
- **WHEN** the owner moves a group in `tasks.md`.
- **THEN** the priorities in `br` follow the new order.
- **AND** no issue is created twice.

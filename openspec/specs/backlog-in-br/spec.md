# backlog-in-br Specification

## Purpose
Open work has one written order, and `br` stores it.

## Requirements

### Requirement: Order lives in br
Each open backlog item SHALL be a `br` issue with a priority. Any item that must wait for another SHALL carry a `br dep` edge to it.

#### Scenario: Item waits on another
- **WHEN** the README needs the Windows route first.
- **THEN** the README issue depends on the Windows issue.
- **AND** `br ready` hides the README issue until the Windows issue closes.

#### Scenario: Owner reorders
- **WHEN** the owner changes a priority or an edge.
- **THEN** `br ready` shows the new order.
- **AND** no issue is created twice.

### Requirement: No standing roadmap change
No unarchivable change that lists open work SHALL stay in the repository.

#### Scenario: Roadmap change archived
- **WHEN** the `roadmap` change is archived with `--skip-specs`.
- **THEN** `openspec/specs/` gains no `backlog-order` capability.
- **AND** no hook requires an issue titled `roadmap: <group>`.

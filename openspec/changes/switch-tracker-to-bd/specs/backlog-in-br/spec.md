# Spec Delta

## RENAMED Requirements

- FROM: `### Requirement: Order lives in br`
- TO: `### Requirement: Order lives in bd`

## MODIFIED Requirements

### Requirement: Order lives in bd
Each open backlog item SHALL be a `bd` issue with a priority. Any item that must wait for another SHALL carry a `bd dep` edge to it.

#### Scenario: Item waits on another
- **WHEN** the README needs the Windows route first.
- **THEN** the README issue depends on the Windows issue.
- **AND** `bd ready` hides the README issue until the Windows issue closes.

#### Scenario: Owner reorders
- **WHEN** the owner changes a priority or an edge.
- **THEN** `bd ready` shows the new order.
- **AND** no issue is created twice.

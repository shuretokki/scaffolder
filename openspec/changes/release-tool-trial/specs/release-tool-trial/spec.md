# Spec Delta

## Purpose

Release tools earn their place in the template through a recorded trial.

## ADDED Requirements

### Requirement: Trial runs outside the template
Any release tool trial SHALL run in a scratch repository and SHALL NOT edit the scaffold template or its workflows.

#### Scenario: Trial finishes
- **WHEN** the trial ends.
- **THEN** the scratch repository holds the workflow and entry files.
- **AND** `git diff` in this repository shows no template change.

### Requirement: Verdict names four results
Each trial SHALL record four results: release pull request, tag workflow, issue id in an entry, and entry survival after a squash merge.

#### Scenario: One result fails
- **WHEN** an entry loses its issue id after the merge.
- **THEN** the verdict lists that result as failed with the cause.
- **AND** the verdict states whether a workaround exists.

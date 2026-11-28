# Spec Delta

## Purpose

A release tool earns its place in the template through a recorded trial.

## ADDED Requirements

### Requirement: Trial runs outside the template
A release tool trial SHALL run in a scratch repository and SHALL NOT edit the scaffold template or its workflows.

#### Scenario: Trial finishes
- **WHEN** the trial ends.
- **THEN** the scratch repository holds the workflow and entry files.
- **AND** `git diff` in this repository shows no template change.

### Requirement: Verdict names four results
The trial SHALL record whether the release pull request opens, whether the tag starts a workflow, whether an entry carries an issue id and a change name, and whether a squash merge keeps the entry.

#### Scenario: One result fails
- **WHEN** an entry loses its issue id after the merge.
- **THEN** the verdict lists that result as failed with the cause.
- **AND** the verdict states whether a workaround exists.

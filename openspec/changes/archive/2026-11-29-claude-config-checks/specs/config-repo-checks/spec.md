# Spec Delta

## Purpose

Changes to the configuration repository pass named checks before they merge.

## ADDED Requirements

### Requirement: Checks run on pull requests
Every pull request to `main` SHALL run `typos` and `zizmor`.

#### Scenario: Pull request opens
- **WHEN** a pull request opens against `main`.
- **THEN** the `typos` and `zizmor` jobs run.
- **AND** each action is pinned to a full commit SHA, with `permissions: {}` at the top.

### Requirement: Auto-merge waits for checks
Branch protection SHALL require both jobs. Auto-merge then queues.

#### Scenario: Auto-merge request
- **WHEN** `gh pr merge --auto --squash --delete-branch` runs on a pull request with a pending check.
- **THEN** GitHub accepts the request and merges once both jobs pass.

#### Scenario: Failing check
- **WHEN** a job fails.
- **THEN** the pull request does not merge.

# Spec Delta

## Purpose

Outside requests reach the tracker only through the owner's decision.

## ADDED Requirements

### Requirement: Owner decides every outside issue
Each new issue SHALL carry the label `triage` until the owner sets `accepted` or `declined`.

#### Scenario: Issue arrives
- **WHEN** someone files an issue.
- **THEN** it has the label `triage`.
- **AND** no `br` issue exists for it.

#### Scenario: Owner accepts
- **WHEN** the owner sets `accepted` and removes `triage`.
- **THEN** a `br` issue exists with `--external-ref gh-<number>`.

### Requirement: Large requests become a change
A request that touches the template, the CI or a spec SHALL get an `openspec` change before any edit.

#### Scenario: Accepted request is large
- **WHEN** an accepted issue touches the template.
- **THEN** `openspec/changes/<name>/proposal.md` links the issue number.
- **AND** the `br` issue stays open until the change archives.

### Requirement: Automation never writes on untrusted input
No workflow SHALL change files, labels or branches from issue text.

#### Scenario: Workflow reads an issue
- **WHEN** a workflow runs on an `issues` event.
- **THEN** it holds `permissions: {}` or read-only grants.
- **AND** it passes issue text only through environment variables.

### Requirement: Session start lists unmapped issues
The session start hook SHALL list `accepted` issues that lack a `br` issue.

#### Scenario: Accepted issue without a `br` issue
- **WHEN** a session starts and issue 7 is `accepted` with no `gh-7` reference.
- **THEN** the hook output names issue 7.

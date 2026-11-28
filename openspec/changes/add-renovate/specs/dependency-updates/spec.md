# Spec Delta

## Purpose

Pinned dependencies move forward through reviewed pull requests.

## ADDED Requirements

### Requirement: Weekly update pull requests
Renovate SHALL run weekly and SHALL open one grouped pull request for minor and patch updates.

#### Scenario: New action release
- **WHEN** a pinned action publishes a new patch release.
- **THEN** Renovate opens a pull request that changes the SHA and its version comment.
- **AND** the required checks run on that pull request.

### Requirement: Renovate uses an App token
Renovate SHALL authenticate with a GitHub App token. `GITHUB_TOKEN` SHALL stay unused for pushes.

#### Scenario: Update pull request opens
- **WHEN** Renovate pushes its branch.
- **THEN** the required checks start on the pull request.

### Requirement: Rendered projects can opt in
Template users SHALL receive the Renovate files through a copier question that defaults to yes.

#### Scenario: Project answers no
- **WHEN** the owner answers no to the `renovate` question.
- **THEN** the rendered project holds neither `renovate.json` nor `renovate.yml`.

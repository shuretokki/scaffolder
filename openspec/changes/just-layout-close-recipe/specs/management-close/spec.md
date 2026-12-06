## ADDED Requirements

### Requirement: Issue closure verifies tracker state
The `management close` recipe SHALL force-close the supplied Beads issues on Linux and Windows and verify that each issue is closed.

#### Scenario: Local issue
- **WHEN** a contributor closes an unlinked issue without a configured GitHub repository.
- **THEN** the recipe verifies that Beads reports the issue as closed.

#### Scenario: GitHub sync is configured
- **WHEN** a contributor closes issues with `github.repository` configured in Beads.
- **THEN** the recipe syncs the requested IDs with `--prefer-local`.
- **AND** it verifies the state of the linked GitHub issues as well as the Beads issues.

#### Scenario: Closure fails
- **WHEN** a command fails or a requested issue is still open in either tracker.
- **THEN** the recipe exits with a nonzero status.

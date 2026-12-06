# Spec Delta

## MODIFIED Requirements

### Requirement: Secret scan runs locally and in CI
Every commit and every pull request SHALL pass `gitleaks`.

#### Scenario: Staged secret
- **WHEN** a commit stages a new token.
- **THEN** the hook blocks the commit and reports the file and rule with the secret redacted.

#### Scenario: Unstaged secret
- **WHEN** a token appears only in an unstaged edit.
- **THEN** the hook leaves the edit in the working tree and Gitleaks does not report it.

#### Scenario: Pull request
- **WHEN** a pull request opens.
- **THEN** the `gitleaks` job scans the full history and passes when it finds nothing.

#### Scenario: Rendered project
- **WHEN** a project renders.
- **THEN** `nix/packages.nix` includes Gitleaks and the hook runs it with `--staged`.
- **AND** the hook and the workflow use `.config/gitleaks.toml`.

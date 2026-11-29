# secret-scan Specification

## Purpose
Secrets stay out of the history of this repository and its rendered projects.

## Requirements

### Requirement: Secret scan runs locally and in CI
Every commit and every pull request SHALL pass `gitleaks`.

#### Scenario: Staged secret
- **WHEN** a commit stages a file with a token.
- **THEN** the git hook fails and names the file and rule.

#### Scenario: Pull request
- **WHEN** a pull request opens.
- **THEN** the `gitleaks` job scans the full history and passes when it finds nothing.

#### Scenario: Rendered project
- **WHEN** a project renders.
- **THEN** `devenv.nix` lists `gitleaks` and `checks.yml` runs it.
- **AND** `.gitleaks.toml` is part of the render.

### Requirement: Allowlist entries carry a reason
Each allowlist entry SHALL name its false positive.

#### Scenario: Entry without a reason
- **WHEN** an entry has no description.
- **THEN** review rejects it.

# Spec Delta

## MODIFIED Requirements

### Requirement: Check toolchain always renders
Every rendered project SHALL carry a flake shell with the check tools, a `just hooks` installer and a checks workflow.

#### Scenario: Default render
- **WHEN** a project renders with default answers.
- **THEN** the default flake shell imports `nix/packages.nix` with Just, Prek and the check tools.
- **AND** `.envrc` activates the flake through nix-direnv.
- **AND** the render omits devenv files.
- **AND** `.github/workflows/checks.yml` runs `reuse`, `typos`, `zizmor`, `lychee`, `actionlint` and `yamllint`.

#### Scenario: Workflow follows the repository rules
- **WHEN** the workflow renders.
- **THEN** every action is pinned to a full commit SHA.
- **AND** `permissions: {}` sits at the top, with grants per job.

#### Scenario: Contributor installs the hook
- **WHEN** a contributor runs `just hooks`.
- **THEN** the installed pre-commit hook runs REUSE, typos, actionlint, yamllint, rumdl and Gitleaks.
- **AND** file-based linters examine matching staged files using the staged content.
- **AND** the installer preserves hooks owned by other tools.

# Scaffolder Config Layout

## ADDED Requirements

### Requirement: Repository checks read the relocated configs

The Scaffolder checkout SHALL store its Gitleaks, rumdl, typos and yamllint configs in `.config/` using the same names as the template. Checks SHALL apply the repository's settings.

#### Scenario: Local and CI checks run from the checkout

- **WHEN** contributors or CI run a repository check for one of these tools
- **THEN** the tool applies the settings in `.config/`.

### Requirement: Mise resolves locked tools

Scaffolder SHALL store its mise config and lockfile in `.config/` and preserve the lockfile's relative sidecar paths.

#### Scenario: Windows contributor installs tools

- **WHEN** a contributor runs `mise install` from the checkout root
- **THEN** mise discovers `.config/mise.toml` and resolves tools using its adjacent lockfile and sidecars.

### Requirement: Renovate reads the GitHub config path

Scaffolder and projects rendered with Renovate enabled SHALL put `renovate.json` in `.github/`.

#### Scenario: An existing project updates

- **WHEN** a project with Renovate enabled updates from a template revision that placed the unmodified config at the root
- **THEN** Copier moves the config to `.github/renovate.json` without a conflict.

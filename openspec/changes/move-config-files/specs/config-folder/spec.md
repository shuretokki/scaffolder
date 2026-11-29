# Spec Delta

## Purpose

Rendered projects keep tool configs out of the root where the tool allows it.

## ADDED Requirements

### Requirement: Tool configs live in folders
A render SHALL place the configs of `rumdl`, `typos`, `yamllint`, `gitleaks` and `mise` in `.config/`, and `renovate.json` in `.github/`.

#### Scenario: Default render
- **WHEN** the template renders with the default answers.
- **THEN** `.config/typos.toml`, `.config/yamllint.yaml`, `.config/rumdl.toml` and `.config/gitleaks.toml` exist.
- **AND** the root holds none of `.typos.toml`, `.yamllint.yaml`, `.rumdl.toml` and `.gitleaks.toml`.

### Requirement: Checks read the moved configs
The justfile, the git hooks and the workflows SHALL pass each moved config to its tool.

#### Scenario: Lint recipe
- **WHEN** a contributor runs `just lint` in a render.
- **THEN** `typos` and `yamllint` run with the files in `.config/`.

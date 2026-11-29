# Spec Delta

## Purpose

Rendered projects with management tools use one task tool that the template pins and checks.

## ADDED Requirements

### Requirement: The task tool is pinned
Rendered projects SHALL install the task tool from a pinned release archive with a checksum.

#### Scenario: Linux render
- **WHEN** a project renders with management tools on.
- **THEN** `devenv.nix` fetches the task tool by version and checksum.
- **AND** no step compiles it from source.

#### Scenario: Windows render
- **WHEN** a project renders with `windows` in `platforms`.
- **THEN** `mise.toml` pins the same version.

### Requirement: Initialization leaves agent files alone
The init recipe SHALL leave agent instruction files and hooks unwritten.

#### Scenario: Fresh project
- **WHEN** a contributor runs the init recipe.
- **THEN** the task tool creates its data folder.
- **AND** the root holds no agent file beyond the one the template wrote.

### Requirement: Existing issues survive the switch
Every issue, dependency and comment of a project that used `br` SHALL survive the switch.

#### Scenario: Import comparison
- **WHEN** a test imports an exported `br` issue file into the new tool.
- **THEN** the issue, dependency and comment counts equal those of the source.

# Spec Delta

## Purpose

Contributors on Windows can install the tools, run the checks and see them pass in CI without Nix.

## ADDED Requirements

### Requirement: Windows files appear only with the platform
Rendering SHALL add the Windows job and its support files only when `windows` is in `platforms`.

#### Scenario: Linux-only project
- **WHEN** a project renders with `platforms` set to `linux`.
- **THEN** `checks.yml` has no Windows job.

#### Scenario: Windows added later
- **WHEN** `copier update` adds `windows` to a rendered project.
- **THEN** `checks.yml` gains the Windows job and nothing else changes in that file.

### Requirement: One file pins the non-Nix tools
`mise.toml` SHALL list every check tool with a version, using a backend that ships a Windows build.

#### Scenario: Fresh Windows machine
- **WHEN** a contributor runs `mise install` in a rendered project.
- **THEN** each check tool resolves to a Windows binary.
- **AND** no step needs Nix, a compiler or administrator rights.

### Requirement: Recipes run on every platform
Each recipe in the `justfile` SHALL run in PowerShell and in a POSIX shell.

#### Scenario: Run the checks
- **WHEN** a contributor runs `just check` on Linux, macOS or Windows.
- **THEN** the same tools run in the same order.

### Requirement: Justfile uses the native features
Rendered `justfile` files SHALL use groups, docs, aliases, OS attributes, native tool checks, confirmation on destructive recipes, and a module for tracker recipes.

#### Scenario: List the recipes
- **WHEN** a contributor runs `just` with no arguments.
- **THEN** the output lists recipes by group, each with a doc line.

#### Scenario: Missing tool
- **WHEN** a recipe needs a tool that is not on `PATH`.
- **THEN** `just` stops with a message that names the tool and the install route.

#### Scenario: Destructive recipe
- **WHEN** a contributor runs a recipe that deletes files.
- **THEN** `just` asks for confirmation first.

#### Scenario: Tracker module off
- **WHEN** `tracker_tools` is false.
- **THEN** the rendered project has no tracker module and no recipe that calls `br`, `openspec` or `okf-rs`.

### Requirement: CI proves the route
CI SHALL run `just check` on `windows-latest`, with each action pinned to a full SHA and `permissions` granted per job.

#### Scenario: Pull request
- **WHEN** a pull request changes a file.
- **THEN** the Windows job runs `just check` and reports a status.

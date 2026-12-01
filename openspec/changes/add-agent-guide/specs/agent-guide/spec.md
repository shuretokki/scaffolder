# Spec Delta

## Purpose

Agents that open a rendered project learn its tools, commands and workflow from one file in the repository.

## ADDED Requirements

### Requirement: Every rendered project carries the guide
Rendering SHALL write the agent guide at the project root.

#### Scenario: Default render
- **WHEN** a project renders with the default answers.
- **THEN** the root holds the guide.
- **AND** the guide points to `.github/CONTRIBUTING.md`, which names the check command and the branch rules.

### Requirement: Sections follow the answers
Each section about a platform, a language or the tracker SHALL appear only when the matching answer is on.

#### Scenario: Linux-only project without the tracker
- **WHEN** a project renders with `platforms` set to `linux` and `tracker_tools` off.
- **THEN** the guide and `.github/CONTRIBUTING.md` have no text about `mise`, `just tracker` or `bd`.

#### Scenario: Tracker added later
- **WHEN** `copier update` turns `tracker_tools` on.
- **THEN** the guide gains the tracker section and nothing else changes in that file.

### Requirement: Named commands exist
Each command that the guide names SHALL exist in the rendered project.

#### Scenario: Recipe check
- **WHEN** the test suite renders the template with every answer combination.
- **THEN** each recipe, script and tool named in the guide resolves in `justfile`, `devenv.nix` or `mise.toml`.

### Requirement: The contributing file routes tasks to files
Rendered `.github/CONTRIBUTING.md` SHALL list the file to edit for adding a recipe, a package and a language dependency.

#### Scenario: Windows project
- **WHEN** a project renders with `windows` in `platforms`.
- **THEN** the routing table names `justfile` for recipes and `mise.toml` next to `devenv.nix` for packages.

#### Scenario: Linux-only project
- **WHEN** a project renders without `windows`.
- **THEN** the routing table names `justfile` for recipes and `devenv.nix` for packages.
- **AND** it names no `mise.toml`.

### Requirement: Contribution rules ship with the project
Rendering SHALL write a `.github/CONTRIBUTING.md` that holds the extension steps and the cross-platform rules for the enabled answers.

#### Scenario: Nuxt project
- **WHEN** a project renders with `nuxt` in `languages`.
- **THEN** `.github/CONTRIBUTING.md` explains adding a package with `bun`.

### Requirement: The guide stays pushable
Guide text SHALL contain no local path, no private note and no name of a contributor tool setting.

#### Scenario: Scan
- **WHEN** a test scans the rendered guide.
- **THEN** it finds no home directory path and no `.local.` file name.

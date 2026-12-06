# Spec Delta

## ADDED Requirements

### Requirement: Copier renders without setup tasks
The template SHALL render with Copier and Git on Linux and Windows and SHALL include all license texts needed by its REUSE annotations.

#### Scenario: Copy a fresh project
- **WHEN** a user runs `copier copy` without granting trust.
- **THEN** Copier renders the requested files without running setup commands.
- **AND** `reuse lint` passes immediately after rendering.

### Requirement: Project owners initialize optional integrations explicitly
The template SHALL expose setup through Just recipes when their integrations are selected.

#### Scenario: Initialize selected integrations
- **WHEN** an owner runs `just pm init` in a fresh project with management enabled.
- **THEN** Beads initializes with automatic export enabled and OpenSpec creates its project files.
- **AND** in a project with agent setup enabled, `just agents init` initializes dotagents for Claude Code.

### Requirement: Existing projects can adopt the task-free template
An update SHALL preserve existing project data and accept the bundled licenses.

#### Scenario: Upgrade a project from a task-enabled revision
- **WHEN** a user runs the one-time update with Copier's trust and skip-tasks flags.
- **THEN** the update adopts the bundled licenses without running the old tasks or overwriting downstream customizations.

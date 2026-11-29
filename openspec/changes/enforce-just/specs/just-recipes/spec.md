# Spec Delta

## Purpose

Every rendered project keeps its recipes in one `justfile`, whatever its platforms.

## ADDED Requirements

### Requirement: Every project carries the justfile
Rendering SHALL write `justfile` at the project root for every answer.

#### Scenario: Linux-only project
- **WHEN** a project renders with `platforms` set to `linux`.
- **THEN** the root holds `justfile`.
- **AND** `just --list` shows the check recipes.

### Requirement: Tracker recipes follow the tracker answer
Rendering SHALL write `tracker.just` when `tracker_tools` is on and only then.

#### Scenario: Tracker without Windows
- **WHEN** a project renders with `tracker_tools` on and without `windows`.
- **THEN** `tracker.just` exists and `justfile` loads it as a module.

#### Scenario: No tracker
- **WHEN** a project renders with `tracker_tools` off.
- **THEN** the render holds no `tracker.just` and no module line.

### Requirement: Drift needs the mise route
Recipe `drift` SHALL exist only when `windows` is on.

#### Scenario: Linux-only project
- **WHEN** a project renders without `windows`.
- **THEN** `justfile` holds no `drift` recipe and no mention of `mise.toml`.

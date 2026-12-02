# Spec Delta

## Purpose

Contributors use the shared check toolchain in a Nix-built Linux image across supported Docker hosts.

## ADDED Requirements

### Requirement: Docker development runs shared checks
This repository and Docker-enabled rendered projects SHALL offer a Nix-built Linux image that runs their shared `just check` workflow without host Nix.

#### Scenario: Docker-only contributor runs checks
- **WHEN** a contributor follows the documented Docker route on a Linux, macOS, or Windows host with Linux container support
- **THEN** the contributor can obtain and run the image without installing Nix on the host
- **AND** the image runs `just check` against the working tree with the project's supported tool selection.

### Requirement: Rendered projects opt into Docker development
Docker development files SHALL follow the `docker_development` answer, which defaults to false. Existing devenv and mise support SHALL remain available.

#### Scenario: Default render
- **WHEN** the Docker answer is omitted or false
- **THEN** the template adds no Docker-specific files or setup steps.

#### Scenario: Docker-enabled render
- **WHEN** a Docker-only host renders a project with Docker development enabled
- **THEN** the documented route completes all required setup without host Nix
- **AND** the result includes the image definition and development instructions.

#### Scenario: Existing project enables Docker
- **WHEN** an existing project enables the Docker route with `copier update`
- **THEN** the update adds Docker support without removing existing platform routes or overwriting unrelated project edits.

### Requirement: Container state preserves project data
Normal Docker development SHALL preserve the host working tree and keep enabled Beads database state on Linux-backed storage.

#### Scenario: Development container is recreated
- **WHEN** a contributor recreates the development container with its existing persistent storage
- **THEN** source edits and Beads issues remain available
- **AND** normal checks can run without access to the host Docker socket.

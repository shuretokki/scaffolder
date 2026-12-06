## ADDED Requirements

### Requirement: Just builds the contributor image
Scaffolder and Docker-enabled renders SHALL provide `just image` for Linux and WSL.

#### Scenario: Build without host Nix
- **WHEN** a contributor runs `just image` with Docker or Podman on Linux or WSL.
- **THEN** the recipe builds the image from a temporary copy of the locked Nix inputs and loads it into the chosen engine.

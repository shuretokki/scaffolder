# Spec Delta

## ADDED Requirements

### Requirement: Contributor image uses the flake shell package pins
The Linux contributor image SHALL share `nix/packages.nix` with the flake shell and use the upstream nixpkgs revision pinned in `flake.lock`.

#### Scenario: Build a contributor image
- **WHEN** a contributor builds the `image` flake output from a locked project.
- **THEN** the image builds from the recorded inputs.
- **AND** its image label records the upstream nixpkgs revision.

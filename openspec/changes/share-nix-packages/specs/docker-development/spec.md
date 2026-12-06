# Spec Delta

## ADDED Requirements

### Requirement: Contributor image shares the development package set

The Linux contributor image SHALL share `nix/packages.nix` with devenv and use the package revisions from `flake.lock`.

#### Scenario: Build a contributor image

- **WHEN** the image is built from the `image` flake output or `scripts/build-image`
- **THEN** its OCI labels record the wrapper and upstream nixpkgs revisions from the locked flake inputs
- **AND** the build uses the existing lock without updating it

### Requirement: Contributor image runs checks as a regular user

The contributor image SHALL default to uid and gid 1000 and provide a writable temporary directory.

#### Scenario: Check a read-only checkout

- **WHEN** the contributor mounts a readable checkout at `/workspace` and disables networking
- **THEN** the default command runs `just check` offline as the contributor user

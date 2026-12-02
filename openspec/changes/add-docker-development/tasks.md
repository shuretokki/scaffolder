# Tasks

## 1. Build and run the image

- [x] 1.1 Factor shared Nix tool selection and build the Linux development image.
- [ ] 1.2 Document maintainer builds and verify the Docker-only build and run route.
- [x] 1.3 Verify check execution, source file ownership, and persistent Beads state.

## 2. Render the opt-in module

- [x] 2.1 After `modularize-copier-template`, add the default-off answer and render the Docker definition and instructions.
- [ ] 2.2 Complete required Copier setup from a Docker-only host with default and optional features.
- [x] 2.3 Test default-off renders and updates that enable Docker while preserving native files and an unrelated downstream edit.

## 3. Verify host support

- [ ] 3.1 Run `just check` in the image on Linux, macOS, and Windows hosts. Record the tested architectures.
- [ ] 3.2 Verify existing devenv and native mise routes still work.
- [ ] 3.3 Review setup and cleanup instructions against the tested commands.

---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Image packages

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/image-packages?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/image-packages?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/image-packages?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/image-packages?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

Build and load different image packages from the same flake.

## Problem

Projects that ship a second image, such as a deployment image built from
`dist/`, need to select a different flake package and include its build inputs.

## Behavior

### Package and context arguments

`just image [package] [context...]` SHALL build the named flake package and load
its image archive. Without arguments, the recipe SHALL build `image` from
`flake.nix`, `flake.lock`, and `nix/`.

Each extra directory SHALL retain its project-relative path in the build
context. The recipe SHALL reject missing directories, paths outside the project,
symlinks, and entries other than directories and regular files.

## Acceptance Criteria

### Default image

- **WHEN** a contributor runs `just image`.
- **THEN** the recipe builds and loads the project's `dev` image.

### Deployment image

- **WHEN** the flake defines `deploy` using `dist/` and a contributor runs
  `just image deploy dist`.
- **THEN** the recipe copies `dist/`, builds `deploy`, and loads its image.

### Invalid context

- **WHEN** an extra context directory is missing or symlinked.
- **THEN** the recipe reports the offending path before starting the engine.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

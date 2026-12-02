# Proposal

## Why

Contributors currently choose between devenv and a native mise setup. Docker can provide the same Linux check environment on Linux, macOS, and Windows hosts without host Nix.

## What Changes

- Add a Nix-built Docker development route for this repository and as an opt-in module for rendered projects.
- Document how maintainers build the image and how contributors use it without installing Nix on the host.
- Keep devenv, native mise, and native Windows checks available.
- Keep production containers and native Windows containers out of scope.

## Capabilities

### New Capabilities

- `docker-development`: run shared development checks in a Nix-built Linux image.

### Modified Capabilities

None. Docker adds a route alongside the existing toolchains.

## Impact

Copier configuration, flake outputs, development recipes, contributor docs, and render and runtime tests. Rendering the module follows `modularize-copier-template`.

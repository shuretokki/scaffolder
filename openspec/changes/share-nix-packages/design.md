# Design

## Context

Copier's `docker_development` answer gates image files. Its management, agent, release, language, and platform selections still control the features in each generated project.

## Decisions

- Always render `nix/packages.nix` and import it from devenv and the optional image. Keep the management package fragment and the existing language and platform fragments.
- Pass the flake's package set into `nix/image.nix`. Use the locked wrapper and upstream flake inputs for the image's revision labels.
- Keep a Linux-only flake output for hosts with Nix. The builder stages `flake.nix`, `flake.lock`, and `nix/`, then builds the output with `--no-update-lock-file`.
- Use uid and gid 1000 for the default runtime, a writable `/tmp`, and a read-only checkout for offline checks.

## Migration Plan

Rebuild the image using the new output or script name. A Copier update removes the `okf-rs` setup and package pins. Existing `okf.toml` files came from the setup task, so project owners can review and remove them separately.

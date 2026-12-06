# Design

## Context

Copier's `docker_development` answer gates image files. Its management, agent, release, language, and platform selections still control the features in each generated project.

## Decisions

- Always render `nix/packages.nix` and import it from devenv and the optional image. Keep the management package fragment and the existing language and platform fragments.
- Resolve both package revisions through `devenv.lock`. Supply a starter lock with Docker-enabled renders and preserve a project's existing lock during updates.
- After `devenv update` refreshes the root `devenv.lock`, copy it to `template/devenv.lock`. The template tests compare the two files byte for byte.
- Keep a Linux-only flake output for hosts with Nix. The builder script uses a staged context with the lock and Nix modules so it can run before the checkout enters Git.
- Use uid and gid 1000 for the default runtime, a writable `/tmp`, and a read-only checkout for offline checks.

## Migration Plan

Rebuild the image using the new output or script name. A Copier update removes the `okf-rs` setup and package pins. Existing `okf.toml` files came from the setup task, so project owners can review and remove them separately.

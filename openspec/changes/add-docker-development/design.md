# Design

## Context

Current flake shells provide devenv. Copier's setup tasks invoke devenv for license downloads and enabled integrations. A Linux container runtime on macOS or Windows does not exercise native checks on those hosts.

## Goals / Non-Goals

**Goals:** Share pinned check tools and `just` recipes with the existing Nix route. Keep generated projects usable from a Docker host without host Nix.

**Non-Goals:** Replace native tool routes, provide a production image, or require per-project registry credentials to follow the documented development route.

## Decisions

- Start with a Nixpkgs `dockerTools.buildLayeredImage` output for Linux. Factor the package selection from the existing Nix setup instead of maintaining a third pin list. Compare the final closure with the native route's requirements.
- Provide a maintainer build path and a Docker-only contributor path. For projects without a published image, use a documented Linux Nix builder running in Docker to load the image into the host engine. Keep normal development containers separate from image builders.
- Render the module behind a default-off `docker_development` answer. Preserve `platforms` for native behavior. Test enabling the module through a single Copier update.
- Run required Copier setup inside the Docker route when the host lacks Nix. Preserve the existing trust boundary for template commands. Avoid treating skipped setup tasks as a successful render.
- Mount the working tree for edits and keep Linux-specific caches and Dolt state on Linux-backed storage. Preserve host source file ownership and avoid mounting host credentials or the Docker socket into normal development containers.

## Risks / Trade-offs

- Tool availability and mount semantics vary by host and architecture. Verify both build outputs and native host runtime smoke tests before documenting support.
- Native checks may catch behavior the Linux image cannot. Keep the existing Windows checks.
- Docker-backed worktrees can expose permissions, line-ending, and file watching issues. Exercise a real rendered project on each host and record any unsupported behavior.

## Migration Plan

Keep the answer off for existing projects until their owners enable it. Document how to remove development containers without deleting the source worktree or tracker data.

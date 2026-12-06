# Proposal

## Why

Scaffolder keeps its own tool configs at the root even though it renders them in dedicated folders. Matching those paths makes it easier to find each tool's settings.

## What Changes

- Move the repository's Gitleaks, rumdl, typos and yamllint configs to `.config/` under the same names as the template.
- Move the mise config, lockfile and dependency sidecars together into `.config/`.
- Move the repository's Renovate config to `.github/`, where the template already renders its copy.
- Update repository checks, workflow filters and license metadata to use the new paths.

## Capabilities

### New Capabilities

- `scaffolder-config-layout` defines where Scaffolder stores its own tool configs and how checks load them.

## Impact

Contributors editing tool pins use `.config/mise.toml`. Projects rendered from current `main` already have Renovate in `.github/`. Knope continues reading its root config.

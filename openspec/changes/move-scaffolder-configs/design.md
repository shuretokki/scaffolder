# Design

## Decisions

- Use the template's config filenames in the Scaffolder checkout. Pass explicit paths to repository recipes and CI checks. The hook installed by `just hooks` loads the lint configs through the recipes.
- Move the mise lockfile beside the config. Keep dependency paths relative to the lockfile and track their sidecars under `.config/mise/locks/`, where mise writes them.
- Keep the rendered Renovate path from `main`. Check both an update from `main` and an update from a revision that still rendered the root path.

## Risks / Trade-offs

- Warming the mise cache can hide a missing sidecar. Check install output and compare the resolved tools after the move.
- In this repository, Gitleaks explicitly extends its built-in rules and adds no rules of its own. Check the diagnostic that names the loaded file and verify that scanning still catches a synthetic finding.

## Context

Branch protection requires `reuse`, `typos`, `zizmor` and `lint`. Five other jobs report but do not gate a merge.
Squash merges leave `main` identical to the pull request result. Runs after a merge repeat the runs before it.

## Decisions

- **Drop the push trigger.** Pull requests already prove each change. Run `checks.yml` by hand through `workflow_dispatch` when needed.
- **Split the heavy jobs by path.** A workflow-level path filter would skip required checks and block merges. Separate workflows can filter by path safely, because the two heavy jobs are not required.
- **Keep job names.** Status names stay `test-update` and `windows`.
- **Bound every job.** Hung jobs stop after 10 minutes instead of the 6 hour default.

## Risks

- Changes that land on `main` through a stale pull request can break `main` without a run. Run `checks.yml` by hand with `workflow_dispatch` when that matters.
- Path lists can miss a file that a heavy job depends on. Add the path when that happens.

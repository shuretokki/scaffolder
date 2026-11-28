## Why

Repository `.claude` has no checks. Auto-merge fails there with "clean status".
Every pull request needs a direct merge, and nothing verifies hook changes before they land.

## What Changes

- Add a `checks.yml` workflow to the `.claude` repository with `typos` and `zizmor`.
- Mark both jobs as required checks on `main`, after each has run once.
- Keep auto-merge and delete-branch-on-merge on. Merges then queue behind the checks.

## Capabilities

### New Capabilities
- `config-repo-checks`: pull requests to the `.claude` repository run named checks, and auto-merge waits for them.

### Modified Capabilities
- None.

## Impact

- Files in the `shuretokki/.claude` repository, not in this one.
- Branch protection settings of `shuretokki/.claude` through `gh api`.
- This change follows the repository setup recipe in the owner's global guide.

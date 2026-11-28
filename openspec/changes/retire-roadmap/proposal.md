# Proposal

## Why

OpenSpec has no backlog concept. Our `roadmap` change holds the order of open work. It grows with every new group and never reaches "all tasks done", which blocks archiving.
Two hooks treat it as a special case. `br` already stores priorities and dependency edges, which is what an order needs.

## What Changes

- Set the order of open work in `br` with priorities and `br dep add` edges.
- Retitle the issues from `roadmap: <group>` to plain titles and drop their external reference to the `roadmap` change.
- Archive the `roadmap` change with `--skip-specs`. Its `backlog-order` requirements then never reach `openspec/specs/`.
- Remove the roadmap checks from the `tracker-guard` and `change-guard` hooks in the `.claude` repository.

## Capabilities

- New capability `backlog-in-br`: open work is ordered and linked inside `br` alone.
- Removed: `backlog-order`, which lived only in the `roadmap` change and was never archived.

## Impact

- `.beads/issues.jsonl` changes: titles, dependencies and external references.
- `openspec/changes/roadmap` moves to `openspec/changes/archive`.
- Hook edits go through their own pull request in the `.claude` repository, and they need the owner's word to push.
- No template or CI file changes.

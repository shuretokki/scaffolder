## Why

Issues and plan requests from other people have no path into `bd` or `openspec`.
Today only the owner's own work gets tracked.
Without rules, an outside request either gets lost or gets built without review.

## What Changes

- Define three labels: `triage` for new issues, `accepted` and `declined` for the owner's decision.
- Map an accepted issue to a `bd` issue with `--external-ref gh-<number>`.
- Send large requests to an `openspec` change, with the issue linked in `proposal.md`.
- Add an issue form to the template. Outside requests then carry the same fields.
- Show accepted issues that have no `bd` issue in the session start hook.

## Capabilities

### New Capabilities
- `issue-triage`: outside issues become tracked work only after the owner accepts them.

### Modified Capabilities
- None.

## Impact

- `~/.claude/hooks/tracker-start.py` in the `.claude` repository gains a read-only `gh issue list` call.
- `template/.github/ISSUE_TEMPLATE/` gains one issue form.
- Group 4 of `roadmap` (the README) describes the flow.
- No workflow writes to the repository. Research on tokens is in `design.md`.

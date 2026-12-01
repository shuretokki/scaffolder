# Design

## Context

`bd` has a GitHub sync (`bd github`) and an `--external-ref` field.
`openspec` has no issue link at all.
Rule 16 of the owner's guide makes `bd` the backlog and `openspec` the change plan.

## Goals / Non-Goals

**Goals:**
- Give every outside request one visible state, set by the owner.
- Keep the mapping from issue to `bd` issue in one field.

**Non-Goals:**
- No bidirectional sync. `bd` stays the source of truth for work in flight.
- No model that reads issue text and writes labels, comments or files.
- No GitHub App for this change. Findings below explain why.

## Decisions

- **Labels hold the state.** `triage`, `accepted` and `declined` need no tool, and GitHub shows them in the list.
- **The owner maps an issue by hand.** `bd create --external-ref gh-<number>` takes one command. Automation would add a write path for little gain.
- **The session hook only reads.** `gh issue list --label accepted --json number,title` runs at session start. Its numbers get compared with `external_ref` in `.beads/issues.jsonl`.
  Alternative: `bd github sync` of the upstream tracker. It exists now that the repository uses `bd`. Trying it comes later.
  Alternative: `specsync` projects a change into a GitHub issue and pulls an issue into a change. It is young and Go-only. Trying it comes later.
- **Issue form in the template.** Fields are the goal, the current behavior and the files affected. This gives the owner the same shape every time.

## Findings on automation and tokens

- Any workflow on `issues.opened` receives text that anyone can write. GitHub names `github.event.issue.title` and `.body` as untrusted input.
- `actions/create-github-app-token` shortens the token life and limits it to the permissions you request. It does not filter what the job does with issue text.
- Advisory GHSA-82fp-gx29-385v (May 2026) shows a triage agent with such a token. Injected issue text still steered labels, comments and titles.
- OWASP advises minimal tools, no secrets and no `write` token when untrusted users trigger an AI step.
- Result: a scoped App token reduces damage but does not remove the risk. Safe automation keeps the model and the write token out of the issue event.
- Later work may add a deterministic labeler. It would set `triage` only, run with `issues: write`, and read text through environment variables.

## Risks / Trade-offs

- Owners can forget to map an accepted issue. Only the session hook reminds them.
- `gh` needs a login on the machine. Without it, the hook prints nothing and the session still starts.
- External references need a stable prefix. This change fixes `gh-<number>`.

# Design

## Context

`br` has no GitHub sync, but it has an `--external-ref` field.
`openspec` has no issue link at all.
Rule 16 of the owner's guide makes `br` the backlog and `openspec` the change plan.

## Goals / Non-Goals

**Goals:**
- Give every outside request one visible state, set by the owner.
- Keep the mapping from issue to `br` issue in one field.

**Non-Goals:**
- No bidirectional sync. `br` stays the source of truth for work in flight.
- No model that reads issue text and writes labels, comments or files.
- No GitHub App for this change. Findings below explain why.

## Decisions

- **Labels hold the state.** `triage`, `accepted` and `declined` need no tool, and GitHub shows them in the list.
- **The owner maps an issue by hand.** `br create --external-ref gh-<number>` takes one command. Automation would add a write path for little gain.
- **The session hook only reads.** `gh issue list --label accepted --json number,title` runs at session start. The hook compares the numbers with `external_ref` in `.beads/issues.jsonl`.
  Alternative: `bd github sync` of the upstream tracker. It does not work with `br`.
  Alternative: `specsync` projects a change into a GitHub issue and pulls an issue into a change. It is young and Go-only, so a trial comes later.
- **Issue form in the template.** Fields are the goal, the current behavior and the files affected. This gives the owner the same shape every time.

## Findings on automation and tokens

- A workflow on `issues.opened` receives text that anyone can write. GitHub names `github.event.issue.title` and `.body` as untrusted input.
- `actions/create-github-app-token` shortens the token life and limits it to the permissions you request. It does not filter what the job does with issue text.
- Advisory GHSA-82fp-gx29-385v (May 2026) shows a triage agent with such a token. Injected issue text still steered labels, comments and titles.
- The OWASP cheat sheet advises minimal tools, no secrets and no `write` token when untrusted users trigger an AI step.
- Result: a scoped App token reduces damage but does not remove the risk. The safe path keeps the model and the write token out of the issue event.
- A later change may add a deterministic labeler. It would set `triage` only, run with `issues: write`, and read text through environment variables.

## Risks / Trade-offs

- The owner can forget to map an accepted issue. The session hook is the only reminder.
- `gh` needs a login on the machine. Without it, the hook prints nothing and the session still starts.
- An external reference needs a stable prefix. This change fixes `gh-<number>`.

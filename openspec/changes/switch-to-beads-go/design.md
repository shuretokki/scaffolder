## Context

Research on 2026-11-29 compared `bd` and `br` from their READMEs and the `bd` release notes.
- `bd` is Go, with Dolt storage inside the binary. `.beads/issues.jsonl` is only an export. It has `bd github sync`, and it supports Windows and FreeBSD.
- `br` is Rust, with SQLite and JSONL, no sync, and no git or hook actions. It imports classic `bd` JSONL, checked against `bd` v0.46.0.
- `bd` v1.4.0 is a one-way schema migration, and v1.2.2 re-released an older line after faulty releases.

## Goals / Non-Goals

**Goals:**
- Decide with evidence whether `bd` serves the template better than `br`.
- Keep a path that loses no existing issue.

**Non-Goals:**
- Starting the switch before the open questions close.
- Mirroring OpenSpec changes into issues.

## Decisions

### Gate first
The change starts with research tasks. Implementation tasks stay blocked until the owner reads the result and agrees.

### Install route
Rule 16 needs pinned release archives with a checksum, never a source build.
The route copies the current `br` derivation: a `fetchurl` per platform with its checksum, and a `mise` pin for Windows.

### Data route
Export the existing issues to JSONL, run a `bd` import on a copy, and compare issue counts, dependencies and comments.
The switch happens only if the comparison shows no loss.

### Sync route
`bd dolt push` stores data under `refs/dolt/data` in the git remote. The design must choose between that and a plain JSONL export committed to git.
The template needs one rule that a contributor can follow without learning Dolt.

### Agent files
`bd init` writes `AGENTS.md` and agent integrations. The template passes `--skip-agents`, so the guide from `add-agent-guide` stays the only agent file.

## Risks / Trade-offs

- Dolt adds a second storage format and a larger binary. The recipes and docs must hide it.
- The upstream release history shows rolled-back releases. Pin one tested version and bump it by hand.
- The switch touches every project that has `br` data. Only this repository and Musubi qualify today.

## Open Questions

- Do `bd` release archives carry a checksum file that the `fetchurl` route can use?
- Does `bd` import the current `.beads/issues.jsonl` without loss?
- Does a plain `git pull` bring other contributors' issues, or does it need `bd dolt pull`?
- Does `bd init --skip-agents` also skip hooks and the Claude integration?
- Does `bd` run on Windows through `mise`, and does it avoid the stack overflow of `br` 0.7.6?
- Does the GitHub sync need a token, and which scopes does it use?

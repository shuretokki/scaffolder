# Proposal

## Why

`release-please` builds notes from Conventional Commits only. It cannot list the `br` issues closed or the OpenSpec changes archived in a release.
Changesets stores each entry as a file in the pull request, so an entry can name an issue id and a change. It targets npm, so its fit for this repository is unproven.

## What Changes

- Run a time-boxed trial of Changesets in a scratch repository, never in this one.
- Record a verdict on whether it can replace `release-please` for a copier template that has no npm package.
- Change nothing in the scaffold template until the owner reads the verdict.

## Capabilities

- New capability `release-tool-trial`: how a release tool is judged before it enters the template.
- No existing capability changes.

## Impact

- The trial needs a private scratch repository on GitHub. Creating it needs the owner's word.
- Findings land in `FINDINGS.local.md`. A follow-up change proposes the real switch if the verdict is yes.
- `release-please` stays in place until that follow-up merges, which deviates from nothing in the owner's guide.

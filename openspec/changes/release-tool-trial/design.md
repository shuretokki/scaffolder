# Design

## Context

Research on 2026-11-29 compared `release-please` 17.11.2, `semantic-release` 26.0.1, `git-cliff`, Changesets 3.1.0, `Knope` and `cocogitto`. Sources were docs pages and comparison articles, with no trial run.
Only `git-cliff` and the change-file tools give a place to add extra data to notes. Changesets is the one the owner chose to test.

## Goals / Non-Goals

**Goals:**
- Learn whether Changesets runs without an npm package.
- Learn whether a custom changelog generator can add the `br` ids and archived changes to each entry.
- Compare the release pull request flow with `release-please`.

**Non-Goals:**
- Replacing `release-please` during the trial.
- Testing `Knope`. It becomes a second trial only if Changesets fails.

## Decisions

- **Use a scratch repository.** A failed trial then costs nothing here, and the template stays untouched.
- **Use a private dummy `package.json`.** Changesets needs a version field to bump. Check whether that is acceptable for a non-npm project.
- **Judge by four questions.** Does the release pull request open? Does the tag start a workflow? Can an entry carry an issue id and a change name? Does a squash merge keep the entry file?
- **Pin the action by SHA with `permissions` per job.** The workflow follows the owner's CI rules from the first line.

## Risks / Trade-offs

- Adding a dummy `package.json` brings a Node dependency to a project that has none. Weigh that cost in the verdict.
- Contributors must write an entry file in each pull request. Missing files could block a release. Check for a CI reminder during the trial.
- Custom generator support was read from docs only. Confirm it works during the trial.

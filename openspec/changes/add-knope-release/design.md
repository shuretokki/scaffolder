# Design

## Context

Changesets and Knope ran in a scratch repository during the release trial, and both passed four results. Knope needs no Node project and takes the bump from Conventional Commits, which `repo-guard` already enforces.
Owner rule 8 names release-please as the default release tool. Release-please did not run in the trial. This change records why Knope is proposed instead.

## Goals / Non-Goals

**Goals:**
- Open a release pull request after each push to `main`.
- Create the tag and the GitHub release when it merges.
- Carry `bd` ids through optional change files.

**Non-Goals:**
- Publishing to a package registry.
- Creating the GitHub App. That is a manual step for the owner.
- Running release-please as a comparison.

## Decisions

- **Knope with the pull request recipe.** All four trial results passed. Commit types `feat`, `fix` and `!` set the bump, which leaves no second manual step.
- **A `version.txt` file read by regex.** Without a version in the repository, Knope reads the last tag and never sees a new version. One text file fixes that.
- **One command per workflow step.** Knope 0.23.2 runs each `Command` step without a shell, which breaks a chained command.
- **App token in both workflows.** A release pull request opened with `GITHUB_TOKEN` starts no checks, and its tag starts no later workflow.
- **Change files in `.changeset/` with random names.** Knope reads every `.md` file there, which keeps the README elsewhere.
- **Pin Knope in the workflow and in `devenv.nix`.** The workflow pins the action to a commit SHA. nixpkgs carries 0.23.2, while the docs describe 0.24.0.

## Risks / Trade-offs

- Pre-1.0 versions bump the patch for a `feat`. Document this in the README.
- Force-pushing the `release` branch needs persisted credentials on checkout. `zizmor` flags that, and an ignore needs a recorded reason.
- Knope is a smaller project than release-please. Its adoption and release cadence are unchecked.
- Release pull request commits read `chore: prepare release`. Workflows skip those commits to avoid a loop.

## Maintenance check

Checked on 2026-11-29. Repository `knope-dev/knope` has 214 stars, 67 open issues and a push on 2026-11-28. Release `0.24.0` appeared on 2026-11-13 and `0.23.2` on 2026-10-22. Action `knope-dev/action` is at `v2.1.2`. nixpkgs carries `0.23.2`, and the workflows pin the same version.

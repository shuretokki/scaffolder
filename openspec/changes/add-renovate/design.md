# Design

## Context

Owner CI rules already fix the shape. `renovate.json` extends `config:recommended` and `helpers:pinGitHubActionDigestsToSemver`, runs weekly, and groups minor and patch updates. `renovate.yml` runs it with a GitHub App token.
This repository has pinned actions and a `flake.lock`. Rendered projects also hold a `devenv.lock`.

## Goals / Non-Goals

**Goals:**
- Keep action SHAs and lock files current through pull requests.
- Ship the same setup to rendered projects.

**Non-Goals:**
- Creating the GitHub App. That is a manual step for the owner.
- Adding Dependabot.
- Enabling the Renovate dashboard issue. It adds noise for a small repository.

## Decisions

- **Self-hosted workflow with an App token.** The token lets update pull requests start the required checks. Hosted Renovate would not follow the owner's rule.
- **One question, `renovate`, default yes.** Projects that cannot hold the App secrets answer no, and `copier update` leaves them unchanged.
- **Same files in both places.** This repository and the template share one fragment under `parts/`, which the copier include pulls in.
- **Request only the permissions the job needs.** The App holds the same set, and a mismatch fails the token step.
- **Check Nix lock support during the build.** The `nix` manager updates `flake.lock`, and support for `devenv.lock` is unclear. Record the result and keep the manager only if it works.

## Risks / Trade-offs

- Rendered projects without the App secrets get a failing `renovate.yml`. List both secrets in the README.
- Automerge needs the required checks to exist. New projects must run their checks once first.
- Weekly grouping delays a security fix by up to a week. Renovate raises vulnerability updates outside the schedule.

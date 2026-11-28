# Proposal

## Why

Workflows pin each action to a commit SHA, and `flake.lock` pins the toolchain. Nothing moves those pins forward.
Every update today is manual and easy to forget. Renovate opens a pull request for each update on a schedule.

## What Changes

- Add `renovate.json` to this repository. It extends `config:recommended` and `helpers:pinGitHubActionDigestsToSemver`, runs weekly, and groups minor and patch updates.
- Add a `renovate.yml` workflow that runs Renovate with a GitHub App token from `actions/create-github-app-token`.
- Add the same two files to the template under a new copier question `renovate`. Rendered projects then get them.
- Give the owner a manual setup list: the App, its `APP_CLIENT_ID` variable and its `APP_PRIVATE_KEY` secret.
- Keep Dependabot out.

## Capabilities

### New Capabilities
- `dependency-updates`: pinned actions and lock files receive update pull requests on a weekly schedule, and minor and patch updates merge after the required checks pass.

### Modified Capabilities
- None.

## Impact

- New files in this repository: `renovate.json` and `.github/workflows/renovate.yml`.
- New files in `template/` and one question in `copier.yml`. Existing projects keep working with `copier update`, since the question has a default.
- Renovate pull requests run the required checks, because the App token starts workflows. Pushes made with `GITHUB_TOKEN` start none.
- Secrets and the App itself are created by the owner, outside the repository.

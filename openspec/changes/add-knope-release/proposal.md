# Proposal

## Why

This repository and its rendered projects have no release flow. Versions and changelogs are written by hand, and nothing creates tags or GitHub releases.
Knope ran end to end in a scratch repository during the release trial. It opened a release pull request, created a tag and a GitHub release, and printed a `br` id from a change file.

## What Changes

- Add `knope.toml`, a `version.txt` file and two workflows to this repository. One workflow opens the release pull request after each push to `main`. Its twin creates the tag and the GitHub release when that pull request merges.
- Add the same files to the template under a new copier question `release` that defaults to no, with a `github_repo` question that Knope needs. Rendered projects then get them.
- Use the GitHub App token from `actions/create-github-app-token`, which also serves `add-renovate`.
- Document the change file format. Change files live in `.changeset/` with random names, and a README stays outside that folder.

## Capabilities

### New Capabilities
- `release-automation`: each push to `main` keeps one release pull request current, and merging it creates the tag and the GitHub release.

### Modified Capabilities
- None.

## Impact

- New files in this repository: `knope.toml`, `version.txt`, `.github/workflows/prepare-release.yml` and `.github/workflows/release.yml`.
- New files in `template/` and one question in `copier.yml`. Existing projects keep working with `copier update`, since the question has a default.
- Knope 0.23.2 from nixpkgs needs one command per step. Its docs describe 0.24.0.
- Owners must create the App with `contents` and `pull-requests` write permissions outside the repository.

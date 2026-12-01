## Why

This repository is private. GitHub bills every runner minute against a monthly limit, and Windows minutes count double.
Every merge to `main` reruns all nine check jobs that the pull request already passed. Docs-only pull requests still start the slow template tests and the Windows job.
Pushes to `main` should only prepare a release.

## What Changes

- Run `checks.yml` on pull requests and on demand. Drop the push to `main`.
- Move `test-update` into `update-tests.yml` and `windows` into `windows.yml`. Each runs on pull requests that touch the paths it covers, and on demand.
- Add `timeout-minutes` to every job in `checks.yml`.
- Leave `prepare-release.yml` as the only workflow that starts on a push to `main`.

## Impact

- Pull requests keep the four required checks (`reuse`, `typos`, `zizmor`, `lint`) under the same names.
- Job names `test-update` and `windows` stay the same. Branch protection needs no change.
- Rendered projects keep their own `checks.yml`. This change does not touch the template.

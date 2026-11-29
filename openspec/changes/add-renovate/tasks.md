## 1. Prepare the App

- [x] 1.1 Ask the owner to create the GitHub App with the job permissions.
- [x] 1.2 Ask the owner to set `APP_CLIENT_ID` and `APP_PRIVATE_KEY` on this repository.
- [x] 1.3 Read `renovate --help` and the config validator help, then record the commands.

## 2. Add Renovate to this repository

- [x] 2.1 Add `renovate.json` with the extends, schedule, grouping and automerge rules.
- [x] 2.2 Add `.github/workflows/renovate.yml` with pinned actions, `permissions: {}` and a per-job grant.
- [x] 2.3 Run `renovate-config-validator`, `zizmor` and `pinact`, and fix each finding.
- [ ] 2.4 Trigger the workflow by hand and confirm it opens an update pull request that runs the required checks.

## 3. Ship it in the template

- [x] 3.1 Move the shared files into `parts/` and add the `renovate` question to `copier.yml`.
- [x] 3.2 Render with both answers and confirm the files appear and disappear.
- [x] 3.3 Extend the update tests so a project without the question still updates.
- [x] 3.4 Check whether the `nix` manager updates `flake.lock` and `devenv.lock`, and record the result. Result: the manager updates `flake.lock` only. Support for `devenv.lock` is an open Renovate request. Updates of `devenv.lock` stay manual until then.
- [x] 3.5 Switch the template files to copier `_exclude`, as the windows files do.

## 4. Close out

- [ ] 4.1 Run the pre-merge docs check, then merge on the owner's word.

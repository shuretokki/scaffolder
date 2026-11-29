## 1. Prepare

- [x] 1.1 Ask the owner to create the GitHub App, or to reuse the one from `add-renovate`, with `contents` and `pull-requests` write permissions.
- [x] 1.2 Ask the owner to set `APP_CLIENT_ID` and `APP_PRIVATE_KEY` on this repository.
- [x] 1.3 Check the latest Knope release, its adoption and its nixpkgs version, then record them in the design.

## 2. Add Knope to this repository

- [x] 2.1 Generate `knope.toml` with `knope --generate`, then edit it to the pull request recipe with one command per step.
- [x] 2.2 Add `version.txt` and the regex entry for it.
- [x] 2.3 Add `prepare-release.yml` and `release.yml` with pinned actions, `permissions: {}` and a per-job grant.
- [x] 2.4 Run `zizmor` and `pinact`, and fix each finding or record why one stays.
- [ ] 2.5 Merge a `feat:` commit and confirm the release pull request, the tag and the GitHub release.

## 3. Ship it in the template

- [x] 3.1 Move the shared files into `parts/` and add the `release` question to `copier.yml`.
- [x] 3.2 Render with both answers and confirm the files appear and disappear.
- [x] 3.3 Extend the update tests so a project without the question still updates.
- [ ] 3.4 Document the change file format and the pre-1.0 bump rule in the README.

## 4. Close out

- [ ] 4.1 Run the pre-merge docs check, then merge on the owner's word.

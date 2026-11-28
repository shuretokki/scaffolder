## 1. Add the trial repository

- [x] 1.1 Ask the owner before creating a private scratch repository on GitHub.
- [x] 1.2 Add `@changesets/cli`, a private `package.json` and a `.changeset/config.json`.
- [x] 1.3 Add a release workflow with the Changesets action, pinned by SHA, with `permissions` per job.

## 2. Run the trial

- [x] 2.1 Merge a pull request with an entry file and watch the release pull request open.
- [x] 2.2 Merge the release pull request and confirm the tag and the GitHub release.
- [x] 2.3 Add a custom changelog generator that prints a `br` id and an archived change name.
- [x] 2.4 Squash-merge a pull request and confirm the entry file survives.

## 3. Write the verdict

- [x] 3.1 Record the four results and the Node cost in `FINDINGS.local.md`.
- [ ] 3.2 Propose the switch as a new change if the verdict is yes.
- [x] 3.3 Run the same trial for `Knope` if the verdict is no.

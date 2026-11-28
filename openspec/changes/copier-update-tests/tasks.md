## 1. Build the harness

- [ ] 1.1 Add `tests/lib.sh` with a function that copies the template to a scratch folder, commits it and tags it.
- [ ] 1.2 Add a function that renders a project from the scratch copy with `--defaults` and `--data` flags.

## 2. Write the flows

- [ ] 2.1 Add `tests/add-platform.sh` for the platform flow.
- [ ] 2.2 Add `tests/add-language.sh` for the language flow.
- [ ] 2.3 Add `tests/tracker-off.sh` for the tracker switch.

## 3. Run the tests

- [ ] 3.1 Add a `devenv.nix` script `test-update` that runs the three files.
- [ ] 3.2 Add a CI job that runs `test-update`, pinned and with `permissions` per job.
- [ ] 3.3 Run `actionlint`, `zizmor`, `yamllint` and `typos` on the changed files.

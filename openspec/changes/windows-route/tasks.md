## 1. Add the tool list

- [x] 1.1 Add `mise.toml` at the root with every check tool, and commit its lock file.
- [ ] 1.2 Install `reuse`, `openspec`, `br` and `okf-rs` through `mise` on a Windows runner.
- [x] 1.3 Run each of them there, and record any tool that needs another backend.
- [x] 1.4 Add `template/mise.toml.jinja` with the same list plus the tracker tools when `tracker_tools` is on.

## 2. Build the recipes

- [x] 2.0 Read `just --help` and the manual of the pinned version, then record the exact settings, attributes and functions in `design.md`.
- [x] 2.1 Add `justfile` with the feature set from the design. Run `check`, `lint` and `init` in PowerShell and in Bash.
- [x] 2.1a Add the tracker module `tracker.just`, and verify `just --list` shows it only when `tracker_tools` is on.
- [x] 2.2 Add `template/justfile.jinja` and call its recipes from the devenv `scripts`.
- [x] 2.3 Add the `hooks` recipe to `justfile` and `template/justfile.jinja`. It writes `.git/hooks/pre-commit` and leaves a hook that it did not write.

## 3. Run it in CI

- [x] 3.1 Add a Windows job to `checks.yml` and `template/.github/workflows/checks.yml.jinja`, pinned, with `permissions` per job and `windows-latest`.
- [x] 3.2 Render the job and the Windows files only when `windows` is in `platforms`.
- [x] 3.3 Add the `drift` recipe to `justfile` and `template/justfile.jinja`. It compares each installed tool version with `mise.toml` and fails on a minor mismatch.

## 4. Check the work

- [ ] 4.1 Run `actionlint`, `zizmor`, `yamllint` and `typos` on the changed files.
- [ ] 4.2 Note the two routes in group 4 of `roadmap` for the README.

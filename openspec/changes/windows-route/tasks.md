## 1. Add the tool list

- [ ] 1.1 Add `mise.toml` at the root with every check tool, and commit its lock file.
- [ ] 1.2 Install `reuse`, `openspec`, `br` and `okf-rs` through `mise` on a Windows runner.
- [ ] 1.3 Run each of them there, and record any tool that needs another backend.
- [ ] 1.4 Add `template/mise.toml.jinja` with the same list plus the tracker tools when `tracker_tools` is on.

## 2. Build the recipes

- [ ] 2.1 Add `justfile` with `check`, `lint` and `init`, and run each in PowerShell and in Bash.
- [ ] 2.2 Add `template/justfile.jinja` and call its recipes from the devenv `scripts`.
- [ ] 2.3 Add `.pre-commit-config.yaml` with `language: system` hooks, and check it does not clash with the devenv git-hooks file.

## 3. Run it in CI

- [ ] 3.1 Add a Windows job to `checks.yml` and `template/.github/workflows/checks.yml.jinja`, pinned, with `permissions` per job and `windows-latest`.
- [ ] 3.2 Render the job and the Windows files only when `windows` is in `platforms`.
- [ ] 3.3 Add a check that compares the tool versions of `devenv.nix` and `mise.toml`.

## 4. Check the work

- [ ] 4.1 Run `actionlint`, `zizmor`, `yamllint` and `typos` on the changed files.
- [ ] 4.2 Note the two routes in group 4 of `roadmap` for the README.

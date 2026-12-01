## 1. Migrate the data

- [x] 1.1 Move `.beads/` aside, run `bd init` with prefix `sc`, and import the old `issues.jsonl`.
- [x] 1.2 Compare issue counts and dependency edges before and after the import.

## 2. Switch this repository

- [ ] 2.1 Remove the `beads_rust` input from `devenv.yaml`, and use `pkgs.beads` in `devenv.nix`.
- [ ] 2.2 Update `mise.toml`, `mise.lock`, `justfile` and `management.just`.
- [ ] 2.3 Update the README and the live OpenSpec specs.

## 3. Switch the template

- [ ] 3.1 Update `devenv.nix.jinja`, `management.just.jinja`, `mise.toml.jinja` and `justfile.jinja`.
- [ ] 3.2 Update `copier.yml` and the contributing guide.

## 4. Check the work

- [ ] 4.1 Run the render tests, `reuse lint`, `typos`, `yamllint` and `rumdl`.
- [ ] 4.2 Validate this change in strict mode.

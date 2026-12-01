## 1. Migrate the data

- [x] 1.1 Move `.beads/` aside, run `bd init` with prefix `sc`, and import the old `issues.jsonl`.
- [x] 1.2 Compare issue counts and dependency edges before and after the import.

## 2. Switch this repository

- [x] 2.1 Remove the `beads_rust` input from `devenv.yaml`, and use `pkgs.beads` in `devenv.nix`.
- [x] 2.2 Update `mise.toml`, `mise.lock`, `justfile` and `management.just`.
- [x] 2.3 Update the README and the live OpenSpec specs.

## 3. Switch the template

- [x] 3.1 Update `devenv.nix.jinja`, `management.just.jinja`, `mise.toml.jinja` and `justfile.jinja`.
- [x] 3.2 Update `copier.yml` and the contributing guide.

## 3b. Align the version pins

- [x] 3b.1 Pin `mise.toml` and `mise.toml.jinja` to the version of `pkgs.beads`, and refresh `mise.lock`.

## 3c. Rebuild the database after a clone

- [x] 3c.1 Add a `bootstrap` management recipe that runs `bd bootstrap --yes`, and name it in the contributing guide.

## 4. Check the work

- [x] 4.1 Run the render tests, `reuse lint`, `typos`, `yamllint` and `rumdl`.
- [x] 4.2 Validate this change in strict mode.

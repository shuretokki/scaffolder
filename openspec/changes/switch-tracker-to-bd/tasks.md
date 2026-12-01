## 1. Move the data

- [x] 1.1 Move `.beads/` aside, run `bd init` with prefix `sc`, and import the old `issues.jsonl`.
- [x] 1.2 Compare issue counts and dependency edges before and after the import.

## 2. Update this repository

- [x] 2.1 Remove the `beads_rust` input from `devenv.yaml`, and use `pkgs.beads` in `devenv.nix`.
- [x] 2.2 Update `mise.toml`, `mise.lock`, `justfile` and `management.just`.
- [x] 2.3 Update the README and the live OpenSpec specs.

## 3. Update the template

- [x] 3.1 Update `devenv.nix.jinja`, `management.just.jinja`, `mise.toml.jinja` and `justfile.jinja`.
- [x] 3.2 Update `copier.yml` and the contributing guide.
- [x] 3.3 Pin `mise.toml` and `mise.toml.jinja` to the version of `pkgs.beads`, and refresh `mise.lock`.
- [x] 3.4 Add a `bootstrap` management recipe that runs `bd bootstrap --yes`, and name it in the contributing guide.
- [x] 3.5 Exclude the generated `.beads` README from the Markdown lint, here and in the template.
- [x] 3.6 Rebuild the issue database before the Windows job runs the management recipes.
- [x] 3.7 Exclude the generated `.beads` files from the typos commit hook, here and in the template.

## 4. Check the work

- [x] 4.1 Run the render tests, `reuse lint`, `typos`, `yamllint` and `rumdl`.
- [x] 4.2 Validate this change in strict mode.

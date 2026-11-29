## 1. Render the files

- [ ] 1.1 Remove the `justfile` entry from `_exclude` in `copier.yml`, and keep the `tracker.just` entry on `tracker_tools` alone.
- [ ] 1.2 Wrap the `drift` recipe and its comment in `template/justfile.jinja` in a `windows` condition.
- [ ] 1.3 Confirm that `template/devenv.nix.jinja` installs `just` for every answer.

## 2. Tests

- [ ] 2.1 Update the file lists in `tests/test_add_platform.py` so `justfile` is no longer a Windows-only file.
- [ ] 2.2 Add render tests for `linux` only, with and without `tracker_tools`, that run `just --list`.
- [ ] 2.3 Run the full suite and fix each failure.

## 3. Check the work

- [ ] 3.1 Render a Linux-only project and run `just check` in its `devenv shell`.
- [ ] 3.2 Run the pre-merge docs check, then merge on the owner's word.

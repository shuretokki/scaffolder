## 1. Render the files

- [x] 1.1 Remove the `justfile` entry from `_exclude` in `copier.yml`, and keep the `tracker.just` entry on `tracker_tools` alone.
- [x] 1.2 Wrap the `drift` recipe and its comment in `template/justfile.jinja` in a `windows` condition.
- [x] 1.3 Confirm that `template/devenv.nix.jinja` installs `just` for every answer.

## 2. Tests

- [x] 2.1 Keep `justfile` in the allowed files of `tests/test_add_platform.py`. Adding `windows` still adds the `drift` recipe.
- [x] 2.2 Add render tests for `linux` only, with and without `tracker_tools`. They check `justfile`, `tracker.just` and the missing `drift` recipe.
- [x] 2.3 Run the full suite and fix each failure.

## 3. Check the work

- [x] 3.1 Render a Linux-only project and a Windows project, then run `just --list`, the format check and `just lint` in them.
- [ ] 3.2 Run the pre-merge docs check, then merge on the owner's word.

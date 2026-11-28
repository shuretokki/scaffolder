## 1. Build the harness

- [x] 1.1 Add `tests/pyproject.toml` with `pytest` and `pytest-copie`, add Python and `uv` to `devenv.nix`, and commit the lock file.
- [x] 1.2 Add a fixture that commits and tags a scratch copy of the template, and check how `pytest-copie` treats a dirty folder.

## 2. Write the flows

- [x] 2.1 Add `tests/test_add_platform.py` for the platform flow.
- [x] 2.2 Add `tests/test_add_language.py` for the language flow.
- [x] 2.3 Add `tests/test_tracker_off.py` for the tracker switch.

## 3. Run the tests

- [x] 3.1 Add a `devenv.nix` script `test-update` that runs `pytest` in `tests/`.
- [x] 3.2 Add a CI job that runs the update tests through `nix shell`, pinned and with `permissions` per job.
- [x] 3.3 Run `actionlint`, `zizmor`, `yamllint` and `typos` on the changed files.

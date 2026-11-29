## 1. Renaming the template

- [ ] 1.1 Rename the answer in `copier.yml` and every `tracker_tools` conditional in `template/`.
- [ ] 1.2 Rename `tracker.just` and `template/tracker.just.jinja` to `management`. Update the module line and group in both `justfile` files.
- [ ] 1.3 Rename the CI step and its recipe call in `checks.yml.jinja`. Use `just management ready`.
- [ ] 1.4 Rename the "Tracker" section of the contributing file to "Management".

## 2. Renaming in the tests

- [ ] 2.1 Rename the answer key in `tests/conftest.py` and the test files.
- [ ] 2.2 Rename `tests/test_tracker_off.py` to `tests/test_management_off.py`.
- [ ] 2.3 Add a scan that finds no `tracker` word in a render as an answer, module or group.

## 3. Checking the work

- [ ] 3.1 Run the full suite once.
- [ ] 3.2 Update the two main specs when the change archives.
- [ ] 3.3 Close the matching `br` task. Note the answer reset in the README line of sc-l83.

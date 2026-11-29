## 1. Template files

- [ ] 1.1 Copy `example-readmes/minimal-readme.md` from upstream to `template/README.md.jinja` and fill it from the answers.
- [ ] 1.2 Add `README.md` to `_skip_if_exists` and add a length validator for `description` in `copier.yml`.
- [ ] 1.3 Add `README.md` to the Apache-2.0 list in `template/REUSE.toml.jinja`.

## 2. Tests

- [ ] 2.1 Add `tests/test_rendered_readme.py` for the render with each platform answer.
- [ ] 2.2 Check that the render passes `rumdl`, `typos` and `reuse lint`.
- [ ] 2.3 Check that an update keeps an edited README.

## 3. Final checks

- [ ] 3.1 Run the affected tests with `-n auto`, and leave the full suite to CI.
- [ ] 3.2 Close the matching `br` task and archive the change after the merge.

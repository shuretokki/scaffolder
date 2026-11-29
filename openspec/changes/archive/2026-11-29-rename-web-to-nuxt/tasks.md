## 1. Rename in the template

- [x] 1.1 Change the `languages` choice in `copier.yml` to `Nuxt (bun): nuxt`.
- [x] 1.2 Rename the two parts files with `git mv`, and update the `include` lines in `template/.gitignore.jinja` and `template/.gitattributes.jinja`.
- [x] 1.3 Change each `'web' in languages` test in `template/` to `'nuxt' in languages`.
- [x] 1.4 Rename the job `web` to `nuxt` in `template/.github/workflows/checks.yml.jinja`, with its step name.

## 2. Tests

- [x] 2.1 Rename `tests/test_web_language.py` to `tests/test_nuxt_language.py`, and rename its constants and function names.
- [x] 2.2 Run the full suite and fix each failure.
- [x] 2.3 Run `copier update` on a project whose answers file lists `web`, and record what copier does. Result: copier drops the unknown `web` answer without an error and sets `languages: []`. Updates then remove the Nuxt parts. Set `languages` to `nuxt` in the answers file before updating.

## 3. Check the work

- [x] 3.1 Render with `nuxt`, and run `yamllint --strict`, `actionlint` and `rumdl check` in the result.
- [x] 3.2 Run the pre-merge docs check, then merge on the owner's word.

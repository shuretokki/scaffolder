## 1. Trim the workflows

- [x] 1.1 Remove the push trigger from `checks.yml` and add `workflow_dispatch`.
- [x] 1.2 Move `test-update` into `update-tests.yml` with a path filter.
- [x] 1.3 Move `windows` into `windows.yml` with a path filter.
- [x] 1.4 Add `timeout-minutes` to every job in `checks.yml`.

## 2. Check the work

- [x] 2.1 Run `actionlint`, `zizmor` and `yamllint`.
- [x] 2.2 Validate this change in strict mode.

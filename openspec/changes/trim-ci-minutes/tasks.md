## 1. Trim repository CI

- [x] 1.1 Run `checks.yml` on pull requests and on demand. Verify `lint` is its only job and uses a full-history checkout.
- [x] 1.2 Move `test-update` and `windows` into separate workflows. Verify their filters against the three pull request examples in `design.md`.
- [x] 1.3 Set a timeout on every job. Check workflow syntax and pins with `just check` and run strict YAML lint on the workflows.

## Workflow follow-up

- Update branch protection after GitHub records the first `lint` run.

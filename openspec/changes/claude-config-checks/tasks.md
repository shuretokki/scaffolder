## 1. Add the checks

- [ ] 1.1 Branch `ci/checks` in the `.claude` repository, and add `.github/workflows/checks.yml` with `typos` and `zizmor`.
- [ ] 1.2 Add `.typos.toml` and run `typos` on the repository, fixing English hits.
- [ ] 1.3 Run `zizmor` and `pinact` on the workflow.

## 2. Require the checks

- [ ] 2.1 Merge the workflow so each job runs once on `main`.
- [ ] 2.2 Add `typos` and `zizmor` as required checks through `gh api -X PUT`.
- [ ] 2.3 Open a test pull request, request auto-merge, and confirm it queues.

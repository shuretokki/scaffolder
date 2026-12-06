## Why

GitHub bills this private repository for each runner job. Routine pull requests start two heavy jobs, and pushes to `main` repeat the checks after merge.

## What Changes

- Run `checks.yml` on pull requests and on demand.
- Combine seven lint jobs into `lint` with one checkout and one Nix installation.
- Move `test-update` and `windows` into path-filtered workflows that also support manual runs.
- Set a timeout for each job in the repository's workflows.

## Impact

After the first run, update branch protection to require `lint` in place of the four previous lint checks. The two heavy jobs keep their names. This change covers the scaffolder repository's CI, while generated projects have their own workflows.

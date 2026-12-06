## Decisions

- Keep `lint` on every pull request, with a ten-minute timeout. Run each tool in a named step and fetch full history for Gitleaks.
- Give each heavy job a thirty-minute timeout and its own workflow. Match the template, shared parts, tests, and tool configuration used by each job. The template suite also watches the root Nix setup. Windows watches all workflow files because it runs the shared workflow checks.
- Keep the native Windows rendered-recipe tests and the generated gitignore verification when moving the Windows job.
- Give the release and Renovate jobs thirty minutes. Release preparation still runs on pushes to `main`.

## Pull request trace

For an opened, reopened, or updated pull request with the indicated change, the workflow triggers select these jobs.

| Changed file | `lint` | `test-update` | `windows` |
| --- | --- | --- | --- |
| `README.md` | Runs for every PR | Skipped by the path filter | Skipped by the path filter |
| `template/README.md.jinja` | Runs for every PR | Matches `template/**` | Matches `template/**` |
| `.github/workflows/update-tests.yml` | Runs for every PR | Matches its own workflow file | Matches `.github/workflows/**` |

Editing only `checks.yml` triggers `lint` and `windows`. Run either heavy workflow manually if a change falls outside its filters.

## Rollout

After GitHub records the first `lint` run, replace the old required check list with `lint` before merging. Keep the heavy jobs optional because their path filters can skip entire runs.

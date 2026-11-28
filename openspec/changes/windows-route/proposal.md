## Why

Devenv needs Nix, and Nix does not run natively on Windows.
Question `platforms` already offers Windows, yet nothing in a rendered project works there.
Contributors on Windows have no way to install the check tools, run the checks or see them pass in CI.

## What Changes

- Add `mise.toml` to the template and to the root. It pins each check tool through the `aqua`, `pypi` and `github` backends.
- Add a `justfile` with the recipes that run on every platform: `check`, `lint` and `init`.
- Add a Windows job to `checks.yml` that installs the tools from `mise.toml` and runs `just check`.
- Render the Windows files only when `windows` is in `platforms`.
- Add a README section that names WSL2 with devenv as the first choice on Windows and the `mise` route as the native one.
- Add a `prek` hook file so the same checks run before each commit without Nix.

## Capabilities

### New Capabilities
- `windows-route`: a project rendered with `windows` has a documented non-Nix setup, shared recipes and a passing Windows CI job.

### Modified Capabilities
- None. Change `template-toolchain` owns `rendered-toolchain`. This change builds after that one merges.

## Impact

- New files at the root and in `template/`: `mise.toml`, `justfile` and `.pre-commit-config.yaml`.
- `template/.github/workflows/checks.yml.jinja` gains one conditional job.
- `copier.yml` gains no question, because `platforms` already exists.
- Group 4 of `roadmap` (the README) documents both routes.
- Each tool version now lives in `devenv.nix` and in `mise.toml`. Drift checks belong to the build tasks.

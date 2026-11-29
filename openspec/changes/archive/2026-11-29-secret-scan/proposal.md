## Why

Nothing scans for secrets in this repository or in rendered projects.
SecretSpec keeps values out of files, but one pasted token in a commit still leaks.
Scanning is the safety net.

## What Changes

- Add `gitleaks` to the check tools of the root `devenv.nix` and of `template/devenv.nix.jinja`.
- Add a `gitleaks` git hook that scans staged changes.
- Add a `gitleaks` job to the root checks and to the rendered `checks.yml`, scanning full history.
- Add a `.gitleaks.toml` with no allowlist entries until a real false positive appears.

## Capabilities

### New Capabilities
- `secret-scan`: staged changes and pull requests are scanned for secrets, locally and in CI.

### Modified Capabilities
- None. Change `template-toolchain` owns `rendered-toolchain`. This change builds after that one merges.

## Impact

- `devenv.nix`, `.gitleaks.toml`, `.github/workflows/` and `REUSE.toml` at the root.
- `template/devenv.nix.jinja`, `template/.gitleaks.toml` and `template/.github/workflows/checks.yml.jinja`.
- Group 4 of `roadmap` (the README) lists the check.

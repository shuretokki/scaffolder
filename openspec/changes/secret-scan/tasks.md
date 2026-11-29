## 1. Prepare

- [x] 1.1 Check the devenv git-hooks option for `gitleaks`, and read the release assets and license. Result: devenv ships a `gitleaks` hook that scans staged changes. nixpkgs holds 8.30.1 under the MIT license.
- [x] 1.2 Run `gitleaks` on this repository and list the findings. Result: 166 commits scanned, no leaks found.

## 2. Add the scan to this repository

- [x] 2.1 Add `gitleaks` to `devenv.nix` with a staged-changes git hook.
- [x] 2.2 Add `.gitleaks.toml` with a reason for each allowlist entry.
- [x] 2.3 Add a `gitleaks` job to the root checks workflow, then run `zizmor` and `pinact`.

## 3. Add the scan to the template

- [x] 3.1 Mirror the tool, hook and config into `template/`.
- [x] 3.2 Add the `gitleaks` job to `checks.yml.jinja`.
- [x] 3.3 Render with trackers on and off, and run `gitleaks` in each result.

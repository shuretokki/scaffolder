## 1. Prepare

- [ ] 1.1 Check the devenv git-hooks option for `gitleaks`, and read the release assets and license.
- [ ] 1.2 Run `gitleaks` on this repository and list the findings.

## 2. Add the scan to this repository

- [ ] 2.1 Add `gitleaks` to `devenv.nix` with a staged-changes git hook.
- [ ] 2.2 Add `.gitleaks.toml` with a reason for each allowlist entry.
- [ ] 2.3 Add a `gitleaks` job to the root checks workflow, then run `zizmor` and `pinact`.

## 3. Add the scan to the template

- [ ] 3.1 Mirror the tool, hook and config into `template/`.
- [ ] 3.2 Add the `gitleaks` job to `checks.yml.jinja`.
- [ ] 3.3 Render with trackers on and off, and run `gitleaks` in each result.

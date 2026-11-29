## 1. Move

- [x] 1.1 Move the template configs into `.config/` and `renovate.json` into `.github/`.
- [x] 1.2 Pass the paths in the justfile, `devenv.nix` hooks and `checks.yml`.
- [x] 1.3 Update the copier excludes, both REUSE files and the tests.

## 2. Check

- [x] 2.1 Run the affected tests and the lint tools in a render.
- [ ] 2.2 Confirm the Windows job finds `.config/mise.toml` and its lock file.

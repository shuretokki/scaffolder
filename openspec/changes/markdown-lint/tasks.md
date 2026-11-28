## 1. Prepare

- [ ] 1.1 Read the `rumdl` `LICENSE` and record the license in `REUSE.toml` terms.
- [ ] 1.2 Run `rumdl check` on this repository and list the failures.

## 2. Add the check to this repository

- [ ] 2.1 Add `rumdl` from the pinned release archive to `devenv.nix`, and add a `rumdl` git hook.
- [ ] 2.2 Add `.rumdl.toml`, with a reason for each disabled rule.
- [ ] 2.3 Add a `rumdl` job to the root checks workflow, then run `zizmor` and `pinact`.

## 3. Add the check to the template

- [ ] 3.1 Mirror the tool, hook and config into `template/`.
- [ ] 3.2 Add the `rumdl` job to `checks.yml.jinja`.
- [ ] 3.3 Render with trackers on and off, and run `rumdl check` in each result.

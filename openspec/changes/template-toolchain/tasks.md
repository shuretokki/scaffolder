## 1. Add the questions

- [ ] 1.1 Add `tracker_tools` (bool, default true) and `copyright_holder` (str) to `copier.yml`.
- [ ] 1.2 Check that `copier update` still runs with the new answers.

## 2. Render the check toolchain

- [ ] 2.1 Add `devenv.nix`, `devenv.yaml` and `.envrc`, keeping the upstream comments.
- [ ] 2.2 Add `.pre-commit-config.yaml`, `.typos.toml` and `.yamllint.yaml`.
- [ ] 2.3 Add `REUSE.toml` with the holder answer, and a task for `reuse download`.
- [ ] 2.4 Add `.github/workflows/checks.yml`, then run `zizmor` and `pinact` on it.

## 3. Render the tracker tools

- [ ] 3.1 Wrap the `openspec`, `br` and `okf-rs` lines in `tracker_tools` conditions.
- [ ] 3.2 Guard `okf-rs` by system.
- [ ] 3.3 Add `_tasks` for `br init`, `openspec init` and `okf-rs init --no-agent-files`.

## 4. Test the render

- [ ] 4.1 Render with trackers on and off, and run the checks in each result.
- [ ] 4.2 Switch `tracker_tools` with `copier update`, using the absolute template path.
- [ ] 4.3 Run `nix develop` on the rendered flake.

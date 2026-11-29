## 1. Research

- [ ] 1.1 Run `dotagents --project init` in a repository that already has a `.gitignore`, and record the result.
- [ ] 1.2 Install `dotagents` through `mise` on Windows and record the result.

## 2. Template files

- [ ] 2.1 Add the `agent_setup` answer to `copier.yml`.
- [ ] 2.2 Add `pkgs.dotagents` to `template/devenv.nix.jinja` and the `mise` entry to `template/mise.toml.jinja`.
- [ ] 2.3 Add `template/agents.toml.jinja` and `template/agents.just.jinja`, and the module line in `template/justfile.jinja`.
- [ ] 2.4 Add the section to the rendered contributing file and the paths to `template/REUSE.toml.jinja`.

## 3. Tests

- [ ] 3.1 Render with the answer on and off, and check the files.
- [ ] 3.2 Check that `agents.toml` and `.mcp.json` pass `reuse lint`.

## 4. Final checks

- [ ] 4.1 Run the affected tests with `-n auto`, and leave the full suite to CI.
- [ ] 4.2 Close `sc-8be`, and archive the change after the merge.

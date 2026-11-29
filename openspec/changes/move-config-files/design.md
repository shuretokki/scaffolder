# Design

## Context

Tested on 2026-11-29 with each tool's help and a scratch render. `rumdl` and `mise` read `.config/` on their own. `typos` ignores `.config/typos.toml`, so it needs `--config`. `yamllint` and `gitleaks` also need a flag.

## Decisions

- **Flags over wrappers.** The justfile, `devenv.nix` hooks and `checks.yml` each pass the path. `typos` and `yamllint` use `settings.configPath` in the hook, and `gitleaks` overrides `entry`.
- **Root stays for tools without an option.** Moving them would break discovery.

## Risks / Trade-offs

- A new tool in the template must be given its flag in three places.
- `mise.lock` may need to sit beside `.config/mise.toml`. The Windows job checks it.

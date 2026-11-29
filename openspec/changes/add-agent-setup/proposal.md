## Why

Skills and MCP servers stay on one machine. Your global git ignore holds `.claude/` and `.agents/`. Teammates who clone a project never receive them.
Teams that share a project need one committed list that each person installs with one command.

## What Changes

- Add an optional answer `agent_setup`, off by default.
- Render an `agents` module with install, list, skill, mcp, remove and doctor recipes, and let copier run `dotagents init` to write `agents.toml`.
- Install `dotagents` from nixpkgs through `devenv.nix`.
- Add a short section to the rendered contributing file.
- Test the install flow in a scratch clone before the build.

## Capabilities

### New Capabilities
- `agent-setup`: states which files a rendered project commits for skills and MCP servers, and how a teammate installs them.

### Modified Capabilities
- None.

## Impact

- Files: `copier.yml`, `template/devenv.nix.jinja`, `template/agents.just.jinja`, `template/justfile.jinja`, `template/.github/CONTRIBUTING.md.jinja`, `template/REUSE.toml.jinja` and tests.
- Rendered projects commit `agents.toml`, `.mcp.json` and the files that dotagents writes for each agent.
- Skills install into `.agents/skills/` and stay out of git.

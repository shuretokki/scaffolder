## Context

Research on 2026-11-29 compared ten tools. `getsentry/dotagents` (nixpkgs 3.4.0) covers skills, MCP servers, hooks and subagents for nine agents. `vercel-labs/skills` covers skills only. `amtiYo/agents` is smaller.
On 2026-11-29 a scratch test ran `init`, `mcp add` and `install`. Then it cloned the result:
- `init` writes `agents.toml`, `.agents/skills/`, `.agents/.gitignore` and a root `.gitignore` that lists `agents.lock`.
- `mcp add context7 --url ...` writes `.mcp.json` and `.cursor/mcp.json`.
- Fresh clones hold only `agents.toml`, `.mcp.json`, `.cursor/` and `.gitignore`. `install` creates the skills folders and leaves `git status` clean.
- Git ignores the lock file. Only a `source@ref` suffix pins a version.
- `add getsentry/skills find-bugs` failed with "Plugin not found". That repository now ships plugins.

## Goals / Non-Goals

**Goals:**
- Let a team share skills and MCP servers through one committed file.
- Keep the answer off by default.

**Non-Goals:**
- Choosing which skills a project uses.
- Replacing personal skills under `~/.agents`.

## Decisions

### Tool
Use `dotagents` from nixpkgs. Rule 16 allows tools from nixpkgs through `devenv.nix`, and the tool needs no Node install on the Nix route.

### Files
Commit `agents.toml`, `.mcp.json` and the agent folders that dotagents writes. Ignore `.agents/skills/` and `agents.lock`, as dotagents does itself.

### Recipes
Copier runs `dotagents --project init --agents claude` once on copy, and the generator writes `agents.toml`.
- `just agents install` runs `dotagents --project install`.
- `just agents list` shows declared skills and servers.
- `just agents skill <source> [names]` adds skills, and `just agents mcp <name> <url>` adds a server.
- `just agents remove <name>` removes a skill, and `just agents mcp-remove <name>` removes a server.
- `just agents doctor` runs `dotagents --project doctor --fix`.

### Pinning
Document `source@ref` for every skill in the rendered contributing file, because the lock file stays out of git.

### Trust
Keep the default trust prompt. Teams add trusted sources with `dotagents trust add`.

## Risks / Trade-offs

- `dotagents` is under a year old, and its flags may change. Pin the nixpkgs version through `devenv.lock`.
- Project MCP servers need approval in Claude Code. Teammates see a prompt on first use.
- `init` may overwrite the rendered `.gitignore`. Test this before the build runs `init` on copy.

## Open Questions

- Tested: `init` appends to an existing `.gitignore` and adds no duplicate on a second run.
- Tested: `mcp remove` leaves the old entry in `.mcp.json`, and the recipe comment tells contributors to edit it by hand.
- Does `mise` install `dotagents` on Windows through the npm backend?
- Which agents does the answer enable by default?

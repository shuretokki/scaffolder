## Why

Coding agents that open a freshly rendered project know nothing about it.
They cannot tell which tools exist, which commands run the checks, or how a change reaches `main`.
Each contributor then repeats the same explanation in every session.
Writing a guide at render time states these facts once, from the answers the project already holds.

## What Changes

- Add one agent guide to the template. It lists the tools of the project, the daily commands, the branch and commit rules, and the tracker workflow.
- Fill each section from the copier answers. Projects without `windows` or `tracker_tools` get no text about them.
- Add a routing table that maps each common task to the file to edit.
- Extend the existing `.github/CONTRIBUTING.md` with a section that holds the extension steps and cross-platform rules, built from parts files per answer.
- Add a short how-to-extend comment to the generated `devenv.nix`, `justfile` and `mise.toml`.
- Keep the guide free of personal paths, private notes and tool names that belong to one contributor.
- Add a render test that fails when the guide names a recipe or script that the project does not have.
- Add a README line that says where the guide lives and how to refresh it with `copier update`.

## Capabilities

### New Capabilities
- `agent-guide`: a rendered project carries a guide with its tools, commands and workflow, and the guide matches the project files.

### Modified Capabilities
- None.

## Impact

- New file `template/AGENTS.md.jinja` and its REUSE entry.
- `copier.yml` gains no question. Guide sections read `platforms`, `languages` and `tracker_tools`.
- `tests/` gains one render test.
- Change `windows-route` supplies the `justfile` recipes that the guide names. This change builds after that one merges.
- Out of scope: guides for one named agent, memory files, and skills.

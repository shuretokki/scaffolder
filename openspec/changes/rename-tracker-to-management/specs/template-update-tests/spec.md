# Spec Delta

## RENAMED Requirements

- FROM: `### Requirement: Tracker switch keeps the tracker folders`
- TO: `### Requirement: Management switch keeps the management folders`

## MODIFIED Requirements

### Requirement: Management switch keeps the management folders
Turning `management_tools` off SHALL remove the tool lines and keep the management folders.

#### Scenario: Turn trackers off
- **WHEN** a project with management tools runs `copier update` with `management_tools` false.
- **THEN** the tool lines leave `devenv.nix`, `REUSE.toml` and `.typos.toml`.
- **AND** `.beads` and `openspec/` stay in place.

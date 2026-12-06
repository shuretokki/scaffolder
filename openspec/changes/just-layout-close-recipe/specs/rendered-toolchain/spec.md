## MODIFIED Requirements

### Requirement: Management tools follow an answer
Answer `management_tools` SHALL decide whether `openspec` and `bd` render.

#### Scenario: Answer is yes
- **WHEN** `management_tools` is true.
- **THEN** `nix/packages.nix` lists OpenSpec and Beads from nixpkgs.
- **AND** the root justfile loads `.config/just/management.just` from the project root.
- **AND** Beads initializes with `--skip-agents`.

#### Scenario: Answer is no
- **WHEN** `management_tools` is false.
- **THEN** the project omits the management packages and recipes.
- **AND** the check toolchain is unchanged.

#### Scenario: Old name gone
- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

## ADDED Requirements

### Requirement: The agent module lives under the just configuration directory
The root justfile SHALL load `.config/just/agents.just` when `agent_setup` is enabled.

#### Scenario: An agent recipe runs
- **WHEN** a contributor calls `just agents install` in an agent-enabled project.
- **THEN** the recipe runs from the project root.

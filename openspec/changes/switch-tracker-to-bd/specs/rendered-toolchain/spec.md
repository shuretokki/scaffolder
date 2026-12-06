# Spec Delta

## MODIFIED Requirements

### Requirement: Management tools follow an answer
Answer `management_tools` SHALL decide whether `openspec` and `bd` render.

#### Scenario: Answer is yes
- **WHEN** `management_tools` is true.
- **THEN** `nix/packages.nix` lists OpenSpec and Beads from nixpkgs.
- **AND** `management.just` and the `management` recipe group render.

#### Scenario: Answer is no
- **WHEN** `management_tools` is false.
- **THEN** the project omits the management packages and recipes.
- **AND** the check toolchain is unchanged.

#### Scenario: Agent files stay out
- **WHEN** `bd` initializes a rendered project.
- **THEN** it runs with `--skip-agents`.

#### Scenario: Old name gone
- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

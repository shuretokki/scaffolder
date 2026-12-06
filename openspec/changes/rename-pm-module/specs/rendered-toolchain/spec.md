# Spec Delta

## MODIFIED Requirements

### Requirement: Management tools follow an answer
Answer `management_tools` SHALL decide whether `openspec`, `bd` and the `pm` module render.

#### Scenario: Answer is yes
- **WHEN** `management_tools` is true.
- **THEN** `nix/packages.nix` lists OpenSpec and Beads from nixpkgs.
- **AND** the root justfile loads `.config/just/pm.just` from the project root with its recipes in the `pm` group.
- **AND** Beads initializes with `--skip-agents`.

#### Scenario: Answer is no
- **WHEN** `management_tools` is false.
- **THEN** the project omits the management packages and the `pm` module.
- **AND** the check toolchain is unchanged.

#### Scenario: Old name gone
- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

#### Scenario: An existing project updates
- **WHEN** a project rendered with the `management` module and `management_tools` true updates without changing its answers.
- **THEN** Copier replaces `.config/just/management.just` with `.config/just/pm.just` without conflicts on a clean render.
- **AND** the `pm` module exposes the same recipes and help text.

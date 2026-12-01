# Spec Delta

## MODIFIED Requirements

### Requirement: Management tools follow an answer
Answer `management_tools` SHALL decide whether `openspec`, `bd` and `okf-rs` render.

#### Scenario: Answer is yes
- **WHEN** `management_tools` is true.
- **THEN** `devenv.nix` lists all three tools.
- **AND** `bd` comes from nixpkgs, and `okf-rs` comes from a pinned release archive with a checksum. No shell compiles them.
- **AND** `management.just` and the `management` recipe group render.

#### Scenario: Answer is no
- **WHEN** `management_tools` is false.
- **THEN** no file names `openspec`, `bd` or `okf-rs`.
- **AND** the check toolchain is unchanged.

#### Scenario: Agent files stay out
- **WHEN** `okf-rs` or `bd` initializes a rendered project.
- **THEN** `okf-rs` runs with `--no-agent-files`, and `bd` runs with `--skip-agents`.
- **AND** they write no `AGENTS.md`, `CLAUDE.md` or `copilot-instructions.md`.

#### Scenario: Old name gone
- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

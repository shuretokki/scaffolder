# rendered-toolchain Specification

## Purpose
Rendered projects carry the same checks as this repository.

## Requirements

### Requirement: Check toolchain always renders
Every rendered project SHALL carry a devenv shell with the check tools, the git hooks that run them, and a checks workflow.

#### Scenario: Default render
- **WHEN** a project renders with default answers.
- **THEN** `devenv.nix` lists `reuse`, `typos`, `yamllint`, `lychee`, `zizmor`, `pinact` and `actionlint`.
- **AND** `.github/workflows/checks.yml` runs `reuse`, `typos`, `zizmor`, `lychee`, `actionlint` and `yamllint`.

#### Scenario: Workflow follows the repository rules
- **WHEN** the workflow renders.
- **THEN** every action is pinned to a full commit SHA.
- **AND** `permissions: {}` sits at the top, with grants per job.

### Requirement: Management tools follow an answer
Answer `management_tools` SHALL decide whether `openspec`, `br` and `okf-rs` render.

#### Scenario: Answer is yes
- **WHEN** `management_tools` is true.
- **THEN** `devenv.nix` lists all three tools.
- **AND** `br` and `okf-rs` come from pinned release archives with a checksum. No shell compiles them.
- **AND** `management.just` and the `management` recipe group render.

#### Scenario: Answer is no
- **WHEN** `management_tools` is false.
- **THEN** no file names `openspec`, `br` or `okf-rs`.
- **AND** the check toolchain is unchanged.

#### Scenario: Agent files stay out
- **WHEN** `okf-rs` initializes a rendered project.
- **THEN** it runs with `--no-agent-files`.
- **AND** it writes no `AGENTS.md`, `CLAUDE.md` or `copilot-instructions.md`.

#### Scenario: Old name gone
- **WHEN** a test scans a render for the word `tracker`.
- **THEN** it finds no use as a recipe group, module or answer name.

### Requirement: Update survives an answer change
Changing `management_tools` with `copier update` SHALL add or remove only the management files.

#### Scenario: Turn trackers off
- **WHEN** a project with management tools runs `copier update -d management_tools=false`.
- **THEN** the management lines leave `devenv.nix`, `REUSE.toml` and `.typos.toml`.
- **AND** the check toolchain files stay.

#### Scenario: Tracker folders stay
- **WHEN** an update turns management off.
- **THEN** `.beads/`, `openspec/` and `okf.toml` stay in the project.
- **AND** you delete them by hand, because `reuse lint` flags them once `REUSE.toml` drops their entries.

## ADDED Requirements

### Requirement: Agent setup follows an answer
Rendered projects SHALL contain the agent setup files only when `agent_setup` is on.

#### Scenario: Answer on
- **WHEN** a project renders with `agent_setup` on.
- **THEN** the root holds `agents.just`, and the copy task writes `agents.toml`.
- **AND** `devenv.nix` installs `dotagents`.

#### Scenario: Answer off
- **WHEN** a project renders with `agent_setup` off.
- **THEN** the root holds neither file.

### Requirement: Teammates install with one command
`just agents install` SHALL create the skill folders from `agents.toml`.

#### Scenario: Fresh clone
- **WHEN** a contributor clones a project and runs `just agents install`.
- **THEN** `.agents/skills/` exists.
- **AND** `git status` shows no change.

### Requirement: Skills stay out of git
Rendered projects SHALL ignore the installed skills and the lock file.

#### Scenario: Install run
- **WHEN** a contributor installs the skills.
- **THEN** git ignores `.agents/skills/` and `agents.lock`.

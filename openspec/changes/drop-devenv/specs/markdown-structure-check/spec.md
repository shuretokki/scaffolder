# Spec Delta

## MODIFIED Requirements

### Requirement: Markdown structure check
Every staged Markdown file SHALL pass `rumdl check` in the installed hook. CI SHALL check the project.

#### Scenario: Clean files
- **WHEN** CI runs on a pull request.
- **THEN** the `rumdl` job passes when every Markdown file follows `.config/rumdl.toml`.

#### Scenario: Heading level jump
- **WHEN** a file skips a heading level.
- **THEN** the check fails and names the file and line.

#### Scenario: One sentence per line
- **WHEN** a paragraph holds one sentence per line.
- **THEN** the check passes because the line length rule stays off.

#### Scenario: Rendered project
- **WHEN** a project renders.
- **THEN** `nix/packages.nix` includes `rumdl` and the hook config runs it on staged Markdown files.
- **AND** `.config/rumdl.toml` is part of the render.

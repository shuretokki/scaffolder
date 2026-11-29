# markdown-structure-check Specification

## Purpose
Markdown files keep one structure across this repository and its rendered projects.

## Requirements

### Requirement: Markdown structure check
Every Markdown file SHALL pass `rumdl check`, locally through a git hook and in CI.

#### Scenario: Clean files
- **WHEN** CI runs on a pull request.
- **THEN** the `rumdl` job passes when every Markdown file follows `.rumdl.toml`.

#### Scenario: Heading level jump
- **WHEN** a file skips a heading level.
- **THEN** the `rumdl` job fails and names the file and line.

#### Scenario: One sentence per line
- **WHEN** a paragraph holds one sentence per line.
- **THEN** the file passes, because the line length rule stays off.

#### Scenario: Rendered project
- **WHEN** a project renders.
- **THEN** `devenv.nix` lists `rumdl` and `checks.yml` runs it.
- **AND** `.rumdl.toml` is part of the render.

## ADDED Requirements

### Requirement: Rendered projects ship a README
Rendered projects SHALL contain a `README.md` in the standard-readme section order, filled from the copier answers.

#### Scenario: Fresh render
- **WHEN** a project renders with any answers.
- **THEN** the root holds `README.md` with the title, the short description, Install, Usage, Contributing and License sections.
- **AND** the title equals `project_name` and the short description equals `description`.

#### Scenario: Windows route
- **WHEN** a project renders with `windows` in `platforms`.
- **THEN** the Install section also names the `mise` route.

### Requirement: Updates keep the README
Copier SHALL leave an existing `README.md` unchanged on update.

#### Scenario: Edited README
- **WHEN** a contributor edits `README.md` and runs `copier update`.
- **THEN** the file keeps the contributor's text.

### Requirement: The README passes the checks
Generated `README.md` files SHALL pass the lint, spelling and licence checks of the rendered project.

#### Scenario: Check run
- **WHEN** a test renders the template and runs `rumdl`, `typos` and `reuse lint`.
- **THEN** each command exits with zero.

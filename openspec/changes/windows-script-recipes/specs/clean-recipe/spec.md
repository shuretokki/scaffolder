## MODIFIED Requirements

### Requirement: Clean follows the platform

The `clean` recipe SHALL use the same implementation on Windows and Unix and remove the Devenv caches on both platforms.

#### Scenario: Linux project

- **WHEN** a contributor confirms `just clean` on Linux
- **THEN** the recipe removes `.devenv` and `.direnv` if present
- **AND** it leaves unrelated project files intact

#### Scenario: Windows project without languages

- **WHEN** a contributor confirms `just clean` on Windows in a project with no selected language
- **THEN** the recipe removes `.devenv` and `.direnv` if present
- **AND** it leaves unrelated project files intact

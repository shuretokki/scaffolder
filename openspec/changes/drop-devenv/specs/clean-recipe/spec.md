# Spec Delta

## MODIFIED Requirements

### Requirement: Clean follows the platform
The rendered `clean` recipe SHALL delete `.direnv` alongside the folders for enabled languages on every supported platform.

#### Scenario: Linux project
- **WHEN** a contributor runs `just clean` and confirms.
- **THEN** the recipe deletes `.direnv` if it exists.

#### Scenario: Windows project without languages
- **WHEN** a contributor runs `just clean` and confirms.
- **THEN** the recipe deletes `.direnv` if it exists.

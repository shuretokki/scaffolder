# clean-recipe Specification

## Purpose
Projects delete caches and build folders with one `just clean` run.

## Requirements

### Requirement: Clean follows the platform
Recipe `clean` SHALL delete `.devenv` and `.direnv` only on Linux and macOS.

#### Scenario: Linux project
- **WHEN** a contributor runs `just clean` on Linux and confirms.
- **THEN** `.devenv` and `.direnv` are gone.

#### Scenario: Windows project without languages
- **WHEN** a project renders with `windows` and no language.
- **THEN** the Windows version of `clean` does not exist.

### Requirement: Clean follows the languages
Recipe `clean` SHALL delete the folders of each enabled language on every system.

#### Scenario: Nuxt project
- **WHEN** a project renders with `nuxt` in `languages`.
- **THEN** `clean` lists `.nuxt`, `.output` and `node_modules` in its prompt.

#### Scenario: Python project
- **WHEN** a project renders with `python` in `languages`.
- **THEN** `clean` lists `.venv`, `.pytest_cache` and `.ruff_cache` in its prompt.

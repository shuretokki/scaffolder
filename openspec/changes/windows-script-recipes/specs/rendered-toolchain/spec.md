## ADDED Requirements

### Requirement: Shared recipes run on the native toolchain

A project rendered for Linux and Windows SHALL list the same recipes on both platforms. The native tool configuration SHALL pin PowerShell and the YAML linter SHALL skip `node_modules/` for every language selection.

#### Scenario: Run shared recipes

- **WHEN** a contributor runs `just --list` on Linux or Windows in the same rendered project
- **THEN** the same recipes are listed
- **AND** `hooks`, `reuse` and `drift` run through a shared Python interpreter command

#### Scenario: Preserve a custom hook

- **WHEN** `just hooks` finds a pre-commit hook without the ownership marker
- **THEN** the recipe fails and leaves the existing hook intact

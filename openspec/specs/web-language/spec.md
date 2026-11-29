# web-language Specification

## Purpose
Rendered web projects start with bun, clean ignore rules and a check job.

## Requirements

### Requirement: Web choice adds bun to the shell
Projects rendered with `nuxt` in `languages` SHALL enable `languages.javascript` with bun in `devenv.nix`.

#### Scenario: Web selected
- **WHEN** a project renders with `languages` set to `nuxt`.
- **THEN** `devenv.nix` enables `languages.javascript` and `bun`.

#### Scenario: Web not selected
- **WHEN** a project renders without `nuxt`.
- **THEN** `devenv.nix` has no `languages.javascript` entry.

### Requirement: Web choice adds ignore and attribute rules
Projects rendered with `nuxt` SHALL ignore Nuxt output and mark the bun lock file as generated.

#### Scenario: Ignore rules
- **WHEN** a project renders with `nuxt`.
- **THEN** `.gitignore` lists `node_modules`, `.nuxt` and `.output`.
- **AND** `.gitattributes` marks `bun.lock` as generated.

### Requirement: Web check job waits for the app
Job `nuxt` SHALL run its steps only when `package.json` exists.

#### Scenario: Empty project
- **WHEN** a rendered project has no `package.json`.
- **THEN** the `nuxt` job skips and the workflow passes.

#### Scenario: Nuxt app present
- **WHEN** `package.json` exists.
- **THEN** the job installs with a frozen lock file and runs `lint` and `typecheck` when the scripts exist.

### Requirement: Adding web through an update changes only language files
Updates that add `nuxt` SHALL touch no file outside the language files.

#### Scenario: Update adds web
- **WHEN** `copier update` adds `nuxt` to a rendered project.
- **THEN** only the answers file, `.gitignore`, `.gitattributes`, `devenv.nix` and `checks.yml` change.

# Spec Delta

## MODIFIED Requirements

### Requirement: Web choice adds bun to the shell
Projects rendered with `nuxt` in `languages` SHALL include Bun and Node.js in `nix/packages.nix`.

#### Scenario: Web selected
- **WHEN** a project renders with `languages` set to `nuxt`.
- **THEN** the default flake shell provides Bun and Node.js.

#### Scenario: Web not selected
- **WHEN** a project renders without `nuxt`.
- **THEN** `nix/packages.nix` omits Bun and Node.js.

### Requirement: Adding web through an update changes only language files
Updates that add `nuxt` SHALL touch only the answers file and files with Nuxt-specific content.

#### Scenario: Update adds web
- **WHEN** `copier update` adds `nuxt` to a rendered project.
- **THEN** the update adds the runtime packages, the guarded workflow job, the ignore and lint settings, the cleanup targets, and the Nuxt contributor instructions.

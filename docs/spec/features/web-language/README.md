---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Web language

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/web-language?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/web-language?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/web-language?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/web-language?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Nuxt projects start with Bun, Git ignore rules, and a check job.

## Problem

Rendered web projects start with bun, clean ignore rules and a check job.

## Behavior

### Web choice adds bun to the shell

Projects rendered with `nuxt` in `languages` SHALL add Bun to `nix/packages.nix`.

### Web choice adds ignore and attribute rules

Projects rendered with `nuxt` SHALL ignore Nuxt output and mark the bun lock file as generated.

### Web check job waits for the app

Job `nuxt` SHALL run its steps only when `package.json` exists.

### Adding web through an update changes only language files

Updates that add `nuxt` SHALL touch no file outside the language files.

## Acceptance Criteria

### Web selected

- **WHEN** a project renders with `languages` set to `nuxt`.
- **THEN** `nix/packages.nix` adds `pkgs.bun`.

### Web not selected

- **WHEN** a project renders without `nuxt`.
- **THEN** the Nuxt module adds no packages.

### Ignore rules

- **WHEN** a project renders with `nuxt`.
- **THEN** `.gitignore` lists `node_modules`, `.nuxt` and `.output`.
- **AND** `.gitattributes` marks `bun.lock` as generated.

### Empty project

- **WHEN** a rendered project has no `package.json`.
- **THEN** the `nuxt` job skips and the workflow passes.

### Nuxt app present

- **WHEN** `package.json` exists.
- **THEN** the job installs with a frozen lock file and runs `lint` and `typecheck` when the scripts exist.

### Update adds web

- **WHEN** `copier update` adds `nuxt` to a rendered project.
- **THEN** only the answers file, `.gitignore`, `.gitattributes`, module-specific tools, and the Nuxt workflow and licence metadata change.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

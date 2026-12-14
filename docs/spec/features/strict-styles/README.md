---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Strict styles

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/strict-styles?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/strict-styles?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/strict-styles?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/strict-styles?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

TypeScript and Nuxt projects can opt in to CSS and HTML linting and formatting checks.

## Problem

Web projects need consistent spacing tokens, stylesheet sizes, and page markup.

## Behavior

### Opt-in rendering

Copier SHALL offer `integration_strict_styles` for TypeScript and Nuxt projects and default to false.

Shared JavaScript tooling SHALL provide strict-style pins as development dependencies in `package.json` for TypeScript and `.config/nuxt/package.json` for Nuxt.

### CSS and HTML checks

Stylelint SHALL check CSS and embedded styles in Vue and HTML. It SHALL enforce token boundaries, a spacing ladder, token-based spacing, and a 400-line limit. It SHALL reject `!important` and `vh` heights. Token paths SHALL be configurable in `stylelint.config.mjs`.

HTML-validate SHALL check standalone HTML for accessible landmarks, image dimensions, and inline-style violations. Oxfmt SHALL check formatting for CSS, Vue, and HTML.

### Check entry points

`just check` SHALL run `just lint-styles`. A pre-commit hook SHALL pass staged CSS, Vue, and HTML paths to that recipe. TypeScript and Nuxt CI jobs SHALL invoke shared checks. Combined projects SHALL use Nuxt CI for shared checks.

## Acceptance Criteria

### Enabled project

- **WHEN** a TypeScript or Nuxt project enables strict styles.
- **THEN** it receives both linter configurations, local rules, and pinned development dependencies in its tool manifest.
- **AND** enabled Renovate projects can receive updates for those pins through its npm manager.

For a Nuxt-only project, merge `.config/nuxt/package.json` development dependencies into your app's `package.json`. Run `bun install` and commit `bun.lock` before using CI.

### Default project

- **WHEN** a project omits strict styles.
- **THEN** it receives no strict-style files, dependency pins, recipe, or hook.

### Spacing ladder

- **WHEN** a density token uses `8px` and styles use that token through `var()`.
- **THEN** `just lint-styles` accepts a valid, formatted fixture.

### Off-ladder spacing

- **WHEN** that density token uses `7px`.
- **THEN** `just lint-styles` reports a spacing-scale violation.

### Node setup

- **WHEN** Node.js is missing or below its supported version.
- **THEN** `just lint-styles` fails with a message listing supported versions.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

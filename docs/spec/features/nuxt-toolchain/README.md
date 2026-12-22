---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Nuxt lint toolchain

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/nuxt-toolchain?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/nuxt-toolchain?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/nuxt-toolchain?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/nuxt-toolchain?op=request-change) |
**Status:** Implementing
**Source Ideas:** [Issue 202](https://github.com/shuretokki/scaffolder/issues/202)

## Summary

Nuxt and TypeScript share lint and analysis tools. Nuxt adds ESLint for Vue.

## Problem

Each Nuxt app must configure checks that TypeScript projects already receive from Scaffolder.

## Behavior

### Shared JavaScript toolchain

Selecting Nuxt or TypeScript SHALL enable one set of oxlint, oxfmt, ast-grep, Semgrep, knip, dependency-cruiser and commitlint configuration, recipes and hooks.

### Additional Nuxt rules

Nuxt SHALL configure ESLint with Nuxt rules, Vue accessibility rules and type-checked TypeScript presets for app, server and test files. ESLint SHALL disable rules covered by oxlint. Nuxt apps own their package manifest and TypeScript settings. [Tailwind source lint](../tailwind-lint/README.md) is an independent opt-in.

### Local and CI checks

Nuxt CI SHALL skip apps without `package.json`. When a manifest exists, CI SHALL install locked dependencies and run `just check`.

## Acceptance Criteria

### Nuxt selected

- **WHEN** a project selects Nuxt alone.
- **THEN** it receives shared checks and Nuxt ESLint configuration.

### Both languages selected

- **WHEN** a project selects Nuxt and TypeScript.
- **THEN** each shared configuration, recipe and hook appears once.

### Both languages selected before app setup

- **WHEN** a fresh project selects Nuxt and TypeScript, installs its packages,
  and has no `nuxt.config.ts`.
- **THEN** `just typecheck`, `just lint-ts`, `just knip`, and `just depcruise`
  pass, and checks that need an app print setup guidance.

### TypeScript selected

- **WHEN** a project selects TypeScript alone.
- **THEN** it retains its existing rendered files and recipes.

## Open Questions

None at this time.

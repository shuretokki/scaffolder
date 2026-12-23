---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Tailwind source lint

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

Tailwind lint checks for conflicting and unknown Tailwind CSS utilities. Nuxt enables these checks by default. Other TypeScript projects can opt in.

## Problem

Mistyped utilities can silently leave styles missing. Utilities that set conflicting properties can make styles depend on CSS rule order.

## Behavior

### Rendering and updates

Copier SHALL offer `integration_tailwind_lint` to TypeScript and Nuxt projects. This option SHALL default to `true` for Nuxt and `false` otherwise. An ineligible render SHALL omit this integration even if it receives a stale enabled answer.

An update from a legacy Nuxt render SHALL use this default when saved answers and update inputs both omit this option. An explicit `false` in saved answers or update inputs SHALL keep Tailwind lint off. This change SHALL introduce no Copier migration or trust requirement.

### Source checks

`just lint-tailwind` SHALL use a dedicated ESLint config for `no-conflicting-classes` and `no-unknown-classes`. Nuxt SHALL also enable `no-concatenated-classes` to retain its prior correctness rules.

This recipe SHALL target `.html` in framework-free TypeScript projects, `.svelte` in SvelteKit projects, and `.vue` in Nuxt projects. Nuxt takes precedence in combined TypeScript and Nuxt renders. Plain TypeScript files are outside this check's scope. Vue and Svelte SHALL delegate TypeScript script blocks to Babel with either app compiler pin. Svelte lint SHALL parse TypeScript with Tailwind lint on or off. Both Svelte lint recipes SHALL use shared parser settings when enabled together.

ESLint SHALL select `app/assets/css/main.css` in Nuxt and `styles/tailwind.css` elsewhere when that path exists. If that path is absent, ESLint SHALL use `.config/lint/tailwind-lint.css`. Projects own their stylesheets, entry selection, and build setup. Copier SHALL manage only its tooling entry and SHALL leave project stylesheets and their license metadata intact.

`just lint-tailwind` SHALL pass when no source files match. In a Nuxt render without its app, this recipe SHALL print a setup message and pass. `just check` SHALL run this recipe only with Tailwind lint enabled. Existing Nuxt ESLint, Svelte lint, and strict style checks retain their own recipes and rule ownership.

## Acceptance Criteria

### Render matrix

- **WHEN** a project selects or omits Tailwind lint with framework-free TypeScript, SvelteKit with TypeScript, Nuxt alone, or Nuxt with TypeScript.
- **THEN** it receives Tailwind lint files, pins, and a recipe only when enabled.
- **AND** strict styles and Svelte checks can coexist with Tailwind lint. Nuxt's general ESLint config contains only its other rules. Combined Nuxt and TypeScript projects receive Nuxt's Tailwind lint pins in `.config/nuxt/package.json`.

### Legacy Nuxt update

- **WHEN** an existing Nuxt project updates across this split.
- **THEN** it gets Tailwind lint unless its saved answers or update inputs opt out. Nuxt and Python projects can update across this change without `--trust`.
- **AND** Copier preserves existing app stylesheet bytes across enable and disable. An enabled project with no app stylesheet receives a tooling entry under `.config/`.

### Source fixtures

- **WHEN** `just lint-tailwind` runs with matching fixture files in a configured project.
- **THEN** a `class="px-2 px-4 definitely-unknown-utility"` attribute reports both rule IDs.
- **AND** `class="px-2 hover:px-4 lint-fixture"` passes when its entry defines `@utility lint-fixture { display: block; }`.
- **AND** `data-label="px-2 px-4 definitely-unknown-utility"` passes because that attribute carries text. Keep both class examples in distinct files or run them in separate passes.

Use `<div>` in `.html` and `.svelte`, and wrap equivalent markup in `<template>` in `.vue`. Add `<script lang="ts">const color: string = 'red';</script>` to Vue and Svelte fixtures to check parser delegation. Run Svelte lint with Tailwind lint on and off. Include `<div :class="'bg-' + color"></div>` to check Nuxt's concatenation rule. Run Tailwind lint with zero source files to verify that an unmatched glob passes.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

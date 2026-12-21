---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Tailwind source lint

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/tailwind-lint?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

TypeScript and Nuxt projects can opt in to checks for conflicting and unknown Tailwind CSS utilities.

## Problem

Mistyped utilities can silently leave styles missing. Utilities that set conflicting properties can make styles depend on CSS rule order.

## Behavior

### Opt-in rendering

Copier SHALL offer `integration_tailwind_lint` to TypeScript and Nuxt projects and default to `false`. An ineligible render SHALL omit this integration even if it receives a stale enabled answer.

An update from a legacy Nuxt render SHALL seed `integration_tailwind_lint` to `true` if neither saved answers nor update inputs already provide it.

### Source checks

`just lint-tailwind` SHALL use a dedicated ESLint config for `no-conflicting-classes` and `no-unknown-classes`. Nuxt SHALL also enable `no-concatenated-classes` to retain its prior correctness rules.

This recipe SHALL target `.html` in framework-free TypeScript projects, `.svelte` in SvelteKit projects, and `.vue` in Nuxt projects. Nuxt takes precedence in combined TypeScript and Nuxt renders. Plain TypeScript files are outside this check's scope. Vue and Svelte SHALL delegate TypeScript script blocks to Babel for syntax parsing with either app compiler pin. With Tailwind lint enabled, both Svelte lint recipes SHALL use shared parser settings.

ESLint SHALL use `app/assets/css/main.css` in Nuxt and `styles/tailwind.css` elsewhere when that path exists. If that path is absent, ESLint SHALL use `.config/tailwind-lint.css`. An invalid or unreadable project path SHALL fail. Projects own their stylesheets, entry selection, and build setup. Copier SHALL manage only its tooling entry and SHALL leave project stylesheets and their license metadata intact.

`just lint-tailwind` SHALL require a readable CSS entry even when no source files match. With a readable entry, an unmatched source glob SHALL pass. `just check` SHALL run this recipe only with Tailwind lint enabled. Existing Nuxt ESLint, Svelte lint, and strict style checks retain their own recipes and rule ownership.

## Acceptance Criteria

### Render matrix

- **WHEN** a project selects or omits Tailwind lint with framework-free TypeScript, SvelteKit with TypeScript, Nuxt alone, or Nuxt with TypeScript.
- **THEN** it receives Tailwind lint files, pins, and a recipe only when enabled.
- **AND** strict styles and Svelte checks can coexist with Tailwind lint. Nuxt's general ESLint config contains only its other rules.

### Legacy Nuxt update

- **WHEN** an existing Nuxt project updates across this split.
- **THEN** it gets Tailwind lint unless its saved answers or update inputs opt out.
- **AND** Copier preserves existing app stylesheet bytes across enable and disable. An enabled project with no app stylesheet receives a tooling entry under `.config/`.

### Source fixtures

- **WHEN** `just lint-tailwind` runs with matching fixture files in a configured project.
- **THEN** a `class="px-2 px-4 definitely-unknown-utility"` attribute reports both rule IDs.
- **AND** `class="px-2 hover:px-4 lint-fixture"` passes when its entry defines `@utility lint-fixture { display: block; }`.
- **AND** `data-label="px-2 px-4 definitely-unknown-utility"` passes because that attribute carries text. Keep both class examples in distinct files or run them in separate passes.

Use `<div>` in `.html` and `.svelte`, and wrap equivalent markup in `<template>` in `.vue`. Add `<script lang="ts">const color: string = 'red';</script>` to Vue and Svelte fixtures to check parser delegation. Include `<div :class="'bg-' + color"></div>` to check Nuxt's concatenation rule. With zero source files, verify that `.config/tailwind-lint.css` passes and a directory in place of app CSS fails.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

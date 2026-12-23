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

Stylelint SHALL check CSS and embedded styles in Vue and HTML. SvelteKit renders SHALL include `.svelte` files and accept Svelte's `:global` selector. Stylelint SHALL enforce token boundaries, a spacing ladder, and token-based spacing. A 400-line limit SHALL apply only to files containing CSS. Svelte, Vue, and HTML files without styles are exempt. Stylelint SHALL reject `!important` and `vh` heights. Token paths SHALL be configurable in `.config/styles/stylelint.config.mjs`.

Stylelint SHALL require a rule name and reason for each suppression and report unused or invalid suppressions.
Authored selectors SHALL have at most four compounds and specificity `0,3,2`. Nesting SHALL stop at two levels, excluding blockless at-rules. Selectors SHALL avoid qualifying classes, attributes, or IDs with a type.
Stylelint SHALL check custom property names against local declarations and configured theme and density files. Missing names with a fallback remain valid. This check does not validate runtime inheritance or cascade.
Browserslist SHALL define browser targets in `.browserslistrc`. Stylelint SHALL warn on unsupported features since compatibility lint cannot validate fallbacks.
Stylelint SHALL group custom properties first, declarations second, and nested rules last. This keeps declaration precedence and fallback order intact. Use logical properties and keywords for flow-relative layout. Physical viewport units remain available for axis-specific behavior.

Spacing declarations and density token definitions SHALL use spacing token names in every `var()` reference, including math expressions and fallbacks. Spacing declarations SHALL accept unitless zero and CSS spacing keywords. Outside density token blocks, spacing token definitions SHALL use a single `var()` reference to a spacing token without a fallback.

CSS property grammar SHALL distinguish named colors from arbitrary names. Literal color checks SHALL cover shorthands and values mixed with `var()`.

HTML-validate SHALL check standalone HTML for accessible landmarks, image dimensions, and inline-style violations. SvelteKit fills `%sveltekit.head%` and `%sveltekit.body%` at render time. Treat `src/app.html` as a template and apply Stylelint and Oxfmt. Oxfmt SHALL check formatting for CSS, Vue, and HTML. Rule files imported by included configurations SHALL pass TypeScript checks in projects that enable `allowJs` and `checkJs`. This covers `max-file-lines.mjs` and both rules in `tools/html-validate`. Generated SvelteKit projects SHALL declare their configured Svelte content mapper as a development dependency.

### Check entry points

`just check` SHALL run `just check-styles`. A pre-commit hook SHALL pass staged CSS, Vue, and HTML paths through its `lint-styles` alias. SvelteKit renders SHALL include staged and discovered `.svelte` paths in Stylelint checks. These checks SHALL exclude `.svelte-kit` output. TypeScript and Nuxt CI jobs SHALL invoke shared checks. Combined projects SHALL use Nuxt CI for shared checks.

Before a project has a root `package.json`, `just check-styles` SHALL print a setup message and pass.

`just format` in write and check modes SHALL use strict style checks' default file selection for CSS, Vue, and HTML. This selection SHALL include source files at project root and in subdirectories, excluding build output and vendored files.

Scaffolder's Linux `update-tests` job SHALL run strict style runtime tests with pinned Bun and Node.js versions.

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
- **THEN** `just check-styles` accepts a valid, formatted fixture.

### Off-ladder spacing

- **WHEN** a density token uses `7px`.
- **THEN** `just check-styles` reports a spacing-scale violation.

### Node setup

- **WHEN** a project has a root `package.json` and Node.js is missing or below its supported version.
- **THEN** `just check-styles` fails with a message listing supported versions.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

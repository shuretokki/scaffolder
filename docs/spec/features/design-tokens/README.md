---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Shared design tokens

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/design-tokens?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/design-tokens?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/design-tokens?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/design-tokens?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

TypeScript, SvelteKit with TypeScript, and Nuxt projects can validate shared design tokens and generate CSS custom properties.

## Problem

Apps and packages need a shared source for colors and spacing that they can validate before building styles.

## Behavior

### Opt-in rendering

`integration_design_tokens` SHALL default to false and render only for TypeScript or Nuxt. A SvelteKit project with TypeScript SHALL support this option. This integration SHALL work independently of strict styles and Tailwind and SHALL use local files for validation and generation.

### Validation and generation

`just check-tokens` SHALL use Open Design Tokens 0.7.0 to validate `tokens/shared.tokens.json` against DTCG Format and Color 2025.10. `just check` SHALL include this validation when enabled.

`just build-tokens` SHALL validate before using Style Dictionary 5.8.1 to generate `generated/design-tokens/tokens.css`. Repeated builds with identical input and dependencies SHALL produce identical CSS. Generated CSS SHALL stay out of Git and separate from strict styles' hand-maintained `theme.css` and `density.css`.

### Generated project guide

Project instructions SHALL show how to import generated CSS in an app or package build. CSS generation SHALL cover sample sRGB colors, `rem` dimensions and whole-token aliases. This subset does not establish full Format or Color generation coverage. Resolver and themes remain unverified and outside this workflow.

## Acceptance Criteria

### Opt-in and opt-out

- **WHEN** a supported project leaves this option off or a project has no supported JavaScript toolchain.
- **THEN** its render omits token files, package pins and recipes.
- **WHEN** a supported project enables this option, including alongside strict styles.
- **THEN** it renders editable token data, local CLI pins, both recipes, licence metadata and a Git ignore rule for output.

### Validation and CSS output

- **WHEN** a contributor checks a document with a broken alias.
- **THEN** validation exits with an error and `just build-tokens` stops before generation.
- **WHEN** a contributor builds from valid sample data twice.
- **THEN** both outputs match and contain an sRGB color, a `rem` dimension and a CSS variable alias.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

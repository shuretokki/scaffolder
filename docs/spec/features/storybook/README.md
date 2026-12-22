---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Storybook component catalog

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/storybook?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/storybook?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/storybook?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/storybook?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

Nuxt projects and SvelteKit projects with TypeScript can opt into a local Storybook catalog with a starter component, story lint and accessibility feedback.

## Problem

Contributors need a way to inspect component states and check story metadata without running app route tests.

## Behavior

### Catalog options

`integration_storybook` SHALL default to off and apply to Nuxt with or without TypeScript and to SvelteKit with TypeScript. `integration_storybook_pseudo_states` SHALL default to off and require Storybook.

### Local feedback

An enabled catalog SHALL ship a CSF starter and `just storybook`, `just build-storybook` and `just lint-stories` recipes. Story lint SHALL check CSF metadata through ESLint. Accessibility findings appear in Storybook's Accessibility panel.

An explicit `just lint-stories` SHALL run ESLint or fail with setup guidance. Nuxt story lint SHALL use tools installed from your root manifest and work before `nuxt.config.ts` exists. `just check` SHALL follow existing Nuxt app readiness and allow a fresh scaffold to defer story lint.

Forced states SHALL use Storybook's pseudo-states addon. Forced styles simulate authored CSS rules. Browser interaction and native focus or hover state still require browser tests.

### Toolchain boundaries

App ESLint and enabled strict style checks SHALL cover component files under `stories/`. Dedicated story lint SHALL cover only JavaScript CSF files and `.storybook/main.js`, using ESLint's JavaScript parser. Route checks and browser test selection SHALL retain their existing scope. Git SHALL ignore static output. Generated source and configuration SHALL have license coverage.

### Compatibility

For SvelteKit catalogs, Storybook 11.0.7 requires SvelteKit 3 and Vite 8. A build with TypeScript 7.1.1-rc can report a peer warning, and Storybook cannot extract Svelte props through TypeScript 7 docgen. Use explicit story args and metadata. App TypeScript pins stay in place.

Nuxt uses `@nuxtjs/storybook` and `@storybook-vue/nuxt` 11.0.1. A standalone fixture built with Nuxt 4.7.1, Vue 3.5.48, Vite 8.4.4 and TypeScript 6.0.3. Use Node.js 22.22.3 or later in its 22.x line, 24.15.0 or later in its 24.x line, or Node.js 26 or later for that Nuxt release.

Scaffolder SHALL include Nuxt catalog pins in `.config/nuxt/package.json`. Merge these development dependencies into your app manifest and install from your project root. Append `@nuxtjs/storybook` to your app's Nuxt modules. Each app owns its framework dependencies and `nuxt.config.ts`. Catalog recipes SHALL use Storybook installed in your project root.

Combined Nuxt and TypeScript renders keep their TypeScript 7.1.1-rc pin. Nuxt's tooling manifest lists TypeScript 6.0.3. On this combined profile, Nuxt app type checking through `vue-tsc` can fail with TypeScript 7. This issue also occurs without Storybook. Nuxt app ESLint still uses `typescript-eslint`, whose 8.75.0 parser declares support below TypeScript 6.1.

## Acceptance Criteria

### Catalog enabled

- **WHEN** a Nuxt render with or without TypeScript, or a SvelteKit and TypeScript render, enables Storybook.
- **THEN** it receives pinned tools in its tooling manifest, a framework-specific starter with JavaScript CSF, local recipes, an accessibility addon, and license and ignore rules. Forced states require their own opt-in.

### Catalog omitted

- **WHEN** a compatible render uses defaults, or an unsupported render supplies Storybook answers.
- **THEN** it omits catalog files, dependencies and recipes.

### Independent checks

- **WHEN** a render enables Storybook with or without browser route tests.
- **THEN** browser recipes follow their own option and story metadata has a dedicated check.

### Build and browser verification

- **WHEN** a contributor builds a supported generated app and opens its static catalog.
- **THEN** its starter renders and its Accessibility panel appears. With forced states enabled, a hover story displays its authored hover style while native hover can stay false.

Local Chrome checks confirmed forced hover in all three supported render profiles. Chrome also showed a missing button name in generated SvelteKit and Nuxt with TypeScript catalogs.

## Open Questions

Should a separate option enforce catalog accessibility checks in CI?

## References

- [Storybook for SvelteKit](https://storybook.js.org/docs/11/get-started/frameworks/sveltekit)
- [Storybook 11.0.7 release](https://github.com/storybookjs/storybook/releases/tag/v11.0.7)
- [Nuxt adapter setup and support matrix](https://github.com/nuxt-modules/storybook/blob/v11.0.1/docs/content/1.getting-started/2.setup.md)
- [Nuxt 4.7.1 package metadata](https://registry.npmjs.org/nuxt/4.7.1)
- [Parser 8.75.0 compiler compatibility](https://registry.npmjs.org/@typescript-eslint%2fparser/8.75.0)

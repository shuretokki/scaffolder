---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: SvelteKit toolchain

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/sveltekit-toolchain?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/sveltekit-toolchain?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/sveltekit-toolchain?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/sveltekit-toolchain?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

SvelteKit checks generate route types before checking TypeScript and Svelte templates.

## Problem

Typed routes import `./$types`, which SvelteKit generates. A fresh render also needs to pass checks before app setup.

## Behavior

### Generate route types

`just sync-svelte` SHALL run `svelte-kit sync` when `vite.config.ts` or `vite.config.js` exists and `@sveltejs/kit` is installed. `typecheck`, `lint-svelte`, `lint-ts`, `knip`, and `depcruise` SHALL share this dependency when `just check` runs them in parallel.

Apps SHALL add `"extends": "$app/tsconfig"` to `tsconfig.json` during setup because a fresh render has no SvelteKit configuration to extend.
Apps SHALL also append `"$app/types"` to `compilerOptions.types` in `tsconfig.json`. This template's `types` list replaces inherited entries, and SvelteKit emits `tsconfig_invalid` if `"$app/types"` is missing.

### Check source and templates

With a Vite config, `just typecheck` SHALL use `tsconfig.svelte.json` and `just lint-svelte` SHALL run `svelte-check`. Without a Vite config, `just typecheck` SHALL use plain TypeScript and `just lint-svelte` SHALL skip `svelte-check`. `just lint-svelte` SHALL run ESLint in both cases.

## Acceptance Criteria

### Typed route

- **WHEN** an app with installed dependencies extends `$app/tsconfig` in `tsconfig.json` and imports `./$types` in a valid route.
- **THEN** `just typecheck` and `just lint-svelte` pass.

### Fresh checkout

- **WHEN** packages are installed and no generated SvelteKit files exist before each check.
- **THEN** `just lint-ts`, `just knip`, and `just depcruise` each pass.

### Production build

- **WHEN** an app with a valid typed route runs `vite build` after SvelteKit setup.
- **THEN** `vite build` passes without a `tsconfig_invalid` warning.

### Template update

- **WHEN** a SvelteKit project changes its description through `copier update` after adding app-owned files and editing `tsconfig.json`.
- **THEN** `copier update` preserves app-owned routes, `src/app.html`, its Vite config with its adapter, and edits to `tsconfig.json`.

### Convention-based modules

- **WHEN** SvelteKit loads a route module, hook, service worker, param matcher, or ambient app types in `src/app.d.ts` by filename or location.
- **THEN** `just depcruise` exempts that module from `no-orphan-source`.

### Unused component

- **WHEN** no file imports a Svelte component under `src/lib`.
- **THEN** `just knip` reports that component as unused.

### Template type error

- **WHEN** a Svelte template misspells `data.title`.
- **THEN** `just typecheck` and `just lint-svelte` fail with a type diagnostic.

### Template lint violation

- **WHEN** a Svelte template uses `{@html label}`.
- **THEN** `just lint-svelte` fails with an ESLint diagnostic.

### No app

- **WHEN** a fresh render with installed tooling has no Vite config.
- **THEN** SvelteKit checks print setup guidance and pass.

### Missing packages

- **WHEN** a Vite config exists and `@sveltejs/kit` is missing from `node_modules`.
- **THEN** checks fail with installation guidance.

### Other frameworks

- **WHEN** a project selects Nuxt or plain TypeScript.
- **THEN** its rendered files remain byte-identical.

## Open Questions

None at this time.

---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Frontend asset budgets and CSS reports

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/frontend-asset-checks?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/frontend-asset-checks?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/frontend-asset-checks?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/frontend-asset-checks?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

TypeScript and Nuxt projects can opt in to compressed size budgets and compiled CSS reports.

## Problem

Developers need to measure what their build produces. Each project chooses which assets to measure and sets its own budgets.

## Behavior

### Opt in independently

Copier SHALL offer `integration_asset_budget` and `integration_css_report` to TypeScript and Nuxt projects. Both SHALL default to false.
Enabled features SHALL add development dependencies and local package scripts. Nuxt projects SHALL receive these entries in `.config/nuxt/package.json` for merging into their app manifest.

### Check built assets

`bun run asset-budget` SHALL run Size Limit with its file plugin against `.size-limit.jsonc` after you build your project.
Your config SHALL start with no active checks and show an editable example. Add your build paths and limits before running a check.
Size Limit SHALL fail for an empty config, a check with no matching files, or an exceeded limit. It measures Brotli size by default and supports gzip per check.

### Report on compiled CSS

`css-report:wallace`, `css-report:stats`, and `css-report:quality` SHALL accept an explicit local compiled CSS path.
Wallace CLI provides a table and optional JSON. CSS Stats and CSS Code Quality provide JSON. Scores are informational.

## Acceptance Criteria

- **WHEN** neither option is enabled, **THEN** Copier adds zero report or budget files, scripts, or dependencies.
- **WHEN** either option is enabled, **THEN** its files and package entries appear in TypeScript and Nuxt renders, including Nuxt without TypeScript and SvelteKit with TypeScript.
- **WHEN** a synthetic build file fits its configured compressed budget, **THEN** Size Limit exits successfully. A smaller limit or missing file produces a failure.
- **WHEN** a compiled stylesheet contains two rules, including one empty rule, **THEN** both metrics reports show two rules and CSS Code Quality reports one `EmptyRules` violation with a successful exit.

## Open Questions

None at this time.

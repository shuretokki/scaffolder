---
format: https://specscore.md/features-index-specification
---

# Features

Feature specifications for this project.

## Index

| Feature | Status | Description |
|---------|--------|-------------|
| [Backlog in Beads](backlog-in-br/README.md) | Stable | Beads keeps open tasks in priority order and tracks their dependencies. |
| [Changelog banner](changelog-banner/README.md) | Stable | The changelog introduces the project before its release notes, and the security policy gives readers reporting steps. |
| [Clean recipe](clean-recipe/README.md) | Stable | Projects remove caches and build folders with one `just clean` run. |
| [Community health files](community-health-files/README.md) | Stable | Each rendered project ships a code of conduct, contribution guide, and security policy. |
| [Markdown structure check](markdown-structure-check/README.md) | Stable | Markdown follows a consistent structure in Scaffolder and its rendered projects. |
| [Rendered toolchain](rendered-toolchain/README.md) | Stable | Rendered projects ship a check toolchain and can opt into project management with Beads and SpecScore. |
| [Secret scan](secret-scan/README.md) | Stable | Gitleaks scans staged changes locally and full history in CI. |
| [Template update tests](template-update-tests/README.md) | Stable | Update tests verify that Copier changes the files for each selected feature and preserves project data. |
| [Web language](web-language/README.md) | Stable | Nuxt projects start with Bun, Git ignore rules, and a check job. |
| [Image packages](image-packages/README.md) | Implementing | Build and load different image packages from the same flake. |
| [Nuxt lint toolchain](nuxt-toolchain/README.md) | Implementing | Nuxt and TypeScript share lint and analysis tools. Nuxt adds ESLint for Vue. |
| [SvelteKit toolchain](sveltekit-toolchain/README.md) | Implementing | SvelteKit checks generate route types before checking TypeScript and Svelte templates. |
| [Optional Effect backend](effect-backend/README.md) | Implementing | TypeScript projects can opt into a standalone Bun server with an Effect HTTP contract. |
| [Python lint and format checks](python-ruff/README.md) | Implementing | Python projects receive Ruff configuration and checks for lint and formatting. |
| [Shared design tokens](design-tokens/README.md) | Implementing | TypeScript, SvelteKit with TypeScript, and Nuxt projects can validate shared design tokens and generate CSS custom properties. |
| [Staged hooks](staged-hooks/README.md) | Implementing | Scaffolder contributors can install a pre-commit hook that checks staged changes through prek. |
| [Storybook component catalog](storybook/README.md) | Implementing | Nuxt projects and SvelteKit projects with TypeScript can opt into a local Storybook catalog with a starter component, story lint and accessibility feedback. |
| [Strict styles](strict-styles/README.md) | Implementing | TypeScript and Nuxt projects can opt in to CSS and HTML linting and formatting checks. |
| [Tailwind source lint](tailwind-lint/README.md) | Implementing | Tailwind lint checks for conflicting and unknown Tailwind CSS utilities. Nuxt enables these checks by default. Other TypeScript projects can opt in. |
| [Frontend asset budgets and CSS reports](frontend-asset-checks/README.md) | Implementing | TypeScript and Nuxt projects can opt in to compressed size budgets and compiled CSS reports. |

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/features-index-specification>

# Design

## Decisions

- Register TypeScript as a language choice and keep its files and fragments under `parts/languages/typescript`.
- Use the shared toolchain, hook configuration, and recipe insertion points. Keep generated lockfiles local to each rendered project.
- Include a small starter entry point with property tests and a Playwright smoke test so every tool has an input on a fresh render.
- Run the compiler, linter, formatter check, unit tests, dependency checks, and static rule checks through `just check`. Run coverage reporting, mutation testing, and Playwright through their own recipes.

## Verification

Test TypeScript alone, with the other modules, and disabled. Render with the portfolio's answers plus TypeScript, install dependencies, and run `just check` in that project.

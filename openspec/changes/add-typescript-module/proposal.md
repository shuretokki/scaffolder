# Proposal

## Why

Projects that use TypeScript currently assemble their own checks, tests, and hook configuration. Scaffolder can render the strict toolchain that the portfolio already uses.

## What Changes

- Add an optional TypeScript module with pinned tools, strict checks, and a runnable starter.
- Add a base EditorConfig to every render and set an 80-column limit for the module's JavaScript and TypeScript files.
- Use prek for TypeScript hooks and group npm development dependencies when Renovate is enabled.

## Capabilities

### New Capabilities

- `typescript-module`

### Modified Capabilities

None.

## Impact

Copier renders, development shells, Just recipes, Git hooks, and render tests.

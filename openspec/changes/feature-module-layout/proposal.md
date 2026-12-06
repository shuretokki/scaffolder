# Proposal

## Why

Adding a feature to Scaffolder requires edits across shared templates. Giving each feature a folder makes its files and contributions easier to find and change.

## What Changes

- Give the existing platform, language, and integration features their own folders and register them in `copier.yml`.
- Document how to add fragments and whole files. Exercise each feature alone, all features together, and a render with every feature disabled.
- **BREAKING** Require Copier 9.5 or later for dynamic file paths.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. Existing answers, output files, and update behavior are retained on supported Copier versions.

## Impact

Copier configuration, template source paths, Git ignore generation, contributor documentation, and render and update tests.

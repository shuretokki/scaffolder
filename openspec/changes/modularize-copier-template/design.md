# Design

## Context

`copier.yml` owns questions, exclusions, and render tasks. `parts/` already holds language and platform fragments for contributor docs, Git attributes, and ignore rules. Shared files such as the flake, justfile, and CI workflow combine multiple features.

## Goals / Non-Goals

**Goals:** Keep shared file ownership clear and give each optional feature a place for its conditional fragments.

**Non-Goals:** Define an extension API or change Copier's output.

## Decisions

- Keep one entry point and one owner per rendered path. Compose shared files from Jinja fragments rather than rendering several competing copies.
- Organize shared fragments under `parts/`. Split questions with Copier includes where useful, while keeping task and migration ordering explicit in the entry point.
- Compare equivalent renders before and after the refactor. Compare paths and content, excluding only expected volatile metadata. Use an absolute source path for tagged update fixtures.

## Risks / Trade-offs

- Duplicate output ownership or changes to merge order can alter generated files. Check shared files with several features enabled together.
- Whitespace changes can create needless update conflicts. Test updates from a release with a downstream edit in a shared file.

## Migration Plan

Existing projects keep their answer file and normal update command. Revert the refactor as a unit if render equivalence fails.

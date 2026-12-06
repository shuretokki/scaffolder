# Design

## Context

Copier reads one answer file and renders one project tree. Several shared files combine independent features in an established order that affects the output bytes.

## Decisions

- Keep answer keys and defaults. Derive an ordered list of active modules in `copier.yml` and omit it from saved answers. A platform or language registers through its choice value. An integration can register through one Boolean question prefixed with `integration_`.
- Let shared templates request fragments by name. Each active module may provide a fragment at that insertion point. The caller supplies common text and the fragment owns its whitespace.
- List complete output files in each module's `files.yml`. Copier's built-in `yield` tag expands those lists into destination files without extra stubs or extensions. This requires Copier 9.5.
- Keep the Linux ignore rules in the same composition as the other platform rules. Leave the unused TypeScript ignore rules in place for Part B.

## Verification

Compare filenames and bytes with renders from `main`, allowing the revision recorded in `.copier-answers.yml` to advance. Update an existing project with downstream edits and confirm they survive the move.

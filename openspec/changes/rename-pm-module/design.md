## Context

The module already lives under `.config/just/` and runs its recipes from the project root. Copier uses `management_tools` to decide whether to render and load it.

## Decisions

- Rename the module file, its import and recipe groups together. Carry over each recipe body and help comment verbatim.
- Keep the answer key and the existing integration fragment paths. Let Copier apply the file move during its normal update.
- Update the REUSE paths and Windows workflow commands in Scaffolder and the template.

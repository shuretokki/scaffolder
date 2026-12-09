---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Template update tests

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/template-update-tests?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/template-update-tests?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/template-update-tests?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/template-update-tests?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Update tests verify that Copier changes the files for each selected feature and preserves project data.

## Problem

Template updates keep working on projects that already rendered.

## Behavior

### Update flows run against a tagged copy

Each test SHALL copy the template to a scratch folder, commit it and tag it before rendering.

### Adding a platform updates the project

Adding a platform through an update SHALL change only the files for that platform.

### Adding a language updates the project

Adding `python` through an update SHALL succeed and leave files unrelated to Python alone.

### Updates preserve features that become optional

The update tests SHALL render a tagged template with browser and mutation testing built in and no saved optional answers for them. An update SHALL keep the files and save `integration_e2e` and `integration_mutation` as `true`.

### Updates respect the TypeScript sample opt-out

An update SHALL keep the saved `skip_typescript_sample` answer and leave both files from `parts/languages/typescript-sample/` absent when the answer is true.

### Management switch keeps the management folders

Turning `management_tools` off SHALL remove the tool lines and keep the management folders.

## Acceptance Criteria

### Scratch template

- **WHEN** a test starts.
- **THEN** the scratch folder holds a git repository with one tag.
- **AND** copier receives its absolute path.

### Add Windows

- **WHEN** a project rendered with `linux` runs `copier update` with `windows` added.
- **THEN** the command exits with code 0.
- **AND** `git diff` lists no file that is unrelated to Windows.

### Add Python

- **WHEN** a project rendered with no language runs `copier update` with `python` added.
- **THEN** the command exits with code 0.
- **AND** `git diff` lists only the answers file and files that belong to Python.

### Turn trackers off

- **WHEN** a project with management tools runs `copier update` with `management_tools` false.
- **THEN** the tool lines leave `nix/packages.nix`, `REUSE.toml` and the check configuration.
- **AND** User files in `.beads/` and `docs/spec/` stay in place.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

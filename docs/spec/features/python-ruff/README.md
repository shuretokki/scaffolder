---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Python lint and format checks

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/python-ruff?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/python-ruff?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/python-ruff?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/python-ruff?op=request-change) |
**Status:** Implementing
**Source Ideas:** [Issue 200](https://github.com/shuretokki/scaffolder/issues/200)

## Summary

Python projects receive Ruff configuration and checks for lint and formatting.

## Problem

Projects choose their own lint rules and line lengths.
Changing line length after a project grows can reformat many files at once.

## Behavior

### Configuration

Selecting Python SHALL render `.config/ruff.toml` with a line length of 72 and select `E`, `F`, `I`, `UP`, `B`, `SIM`, `TC`, `ARG`, `C4`, `PERF`, `PT`, `ASYNC`, `FAST`, `S`, `G`, `N`, `LOG`, and `RUF`.
`TC` is Ruff's current spelling for `TCH`.
Files under `tests/` and files named `test_*.py` or `*_test.py` SHALL ignore `S101`.

### Adoption

Recipes and hooks SHALL use Ruff's native discovery if a project root contains `ruff.toml`, `.ruff.toml`, or a `[tool.ruff]` table in `pyproject.toml`.
Ruff subtables in `pyproject.toml` count as Ruff settings.
Otherwise, both SHALL explicitly use `.config/ruff.toml`, including when `pyproject.toml` has no Ruff settings.
If `.config/ruff.toml` already exists, Copier SHALL preserve it.

### Checks and tool versions

`just check` SHALL run `python-lint` and `python-format-check` without rewriting sources.
Generated CI SHALL run both checks even when a project has no Python sources or also selects a JavaScript language.
Prek SHALL run both checks on staged Python files and respect Ruff exclusions.
Mise and Nix SHALL use Ruff 0.17.7, released on 2026-12-10.
Nix SHALL fetch checksum-pinned Ruff release archives because this template's existing Nixpkgs pin supplies Ruff 0.17.4.
Recipes and hooks SHALL use `uv run --isolated` to keep Ruff in an unactivated project `.venv` from taking precedence over Ruff on `PATH`.
Both SHALL use `python -I` to isolate standard library imports from project modules and `PYTHONPATH`.

## Acceptance Criteria

### Python selected

- **WHEN** a project selects Python.
- **THEN** its Ruff configuration, recipes, hooks, and CI jobs follow this spec.
- **AND** those recipes let `just check` pass with an empty source tree when all other checks pass.

### Python sources need changes

- **WHEN** Python sources contain a lint violation or need formatting.
- **THEN** each corresponding check exits with an error and leaves those sources intact.

### Existing Ruff settings

- **WHEN** an unattended update adds these checks to a project with Ruff settings in its root.
- **THEN** both recipes and hooks use Ruff's discovery rules.

### Package manifest without Ruff settings

- **WHEN** a project root has only a `pyproject.toml` without Ruff settings.
- **THEN** both recipes and hooks use `.config/ruff.toml`.

### Python omitted

- **WHEN** a project omits Python.
- **THEN** its rendered files and checks match existing behavior.

## Open Questions

None at this time.

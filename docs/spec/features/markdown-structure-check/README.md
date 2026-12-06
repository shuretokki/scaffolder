---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Markdown structure check

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/markdown-structure-check?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/markdown-structure-check?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/markdown-structure-check?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/markdown-structure-check?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Markdown follows a consistent structure in Scaffolder and its rendered projects.

## Problem

Markdown files keep one structure across this repository and its rendered projects.

## Behavior

### Markdown structure check

Every Markdown file SHALL pass `rumdl check`, locally through a git hook and in CI.

## Acceptance Criteria

### Clean files

- **WHEN** CI runs on a pull request.
- **THEN** the `rumdl` job passes when every Markdown file follows `.config/rumdl.toml`.

### Heading level jump

- **WHEN** a file skips a heading level.
- **THEN** the `rumdl` job fails and names the file and line.

### One sentence per line

- **WHEN** a paragraph holds one sentence per line.
- **THEN** the file passes, because the line length rule stays off.

### Rendered project

- **WHEN** a project renders.
- **THEN** `nix/packages.nix` lists `rumdl` and `checks.yml` runs it.
- **AND** `.config/rumdl.toml` is part of the render.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

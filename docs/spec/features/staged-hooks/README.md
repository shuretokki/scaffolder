---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Staged hooks

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/staged-hooks?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/staged-hooks?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/staged-hooks?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/staged-hooks?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

Scaffolder contributors can install a pre-commit hook that checks staged changes through prek.

## Problem

Scaffolder's hook runs spelling, YAML and workflow checks across the checkout.
Contributors need faster feedback on staged changes, especially when a staged change contains a secret.

## Behavior

### Hook installation

On POSIX and native Windows, `just hooks` SHALL install a pre-commit shim that runs prek with `.config/prek.yaml`.
Installation SHALL refuse to replace a hook without the `written by just hooks` marker or a hook that is a symbolic link.
The shim SHALL run prek through mise when mise is on `PATH` and invoke prek directly otherwise.

### Checks before a commit

prek SHALL pass staged text files to typos, staged workflow YAML to actionlint, staged YAML to yamllint and staged Markdown to rumdl.
Gitleaks SHALL scan the staged diff with redacted output at every commit attempt.
REUSE SHALL check license metadata across the repository.
Git SHALL stop the commit when any hook fails.
This setup SHALL install only the pre-commit stage. Full pre-push checks add latency, and commitlint requires Bun.

## Acceptance Criteria

### Install or update the hook

- **WHEN** a contributor runs `just hooks` in a clone with no pre-commit hook or with a shim that the recipe wrote.
- **THEN** Git uses the installed shim to dispatch the pre-commit checks through prek.

### Protect an existing hook

- **WHEN** a contributor runs `just hooks` with an unmarked hook or a symbolic link at the pre-commit path.
- **THEN** the recipe reports the conflict and leaves the existing hook untouched.

### Lint staged Markdown

- **WHEN** a contributor tries to commit a staged Markdown file with a lint error.
- **THEN** rumdl reports the error and Git stops the commit.

### Detect a staged secret

- **WHEN** a contributor tries to commit a staged change that matches a Gitleaks rule.
- **THEN** Gitleaks reports the failure and Git stops the commit.
- **AND** Gitleaks redacts the detected secret from its output.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

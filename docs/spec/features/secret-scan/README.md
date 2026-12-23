---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Secret scan

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/secret-scan?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/secret-scan?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/secret-scan?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/secret-scan?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Gitleaks scans staged changes locally and full history in CI.

## Problem

Secrets stay out of the history of this repository and its rendered projects.

## Behavior

### Secret scan runs locally and in CI

Every commit and every pull request SHALL pass `gitleaks`.

### Allowlist entries carry a reason

Each allowlist entry SHALL name its false positive.

## Acceptance Criteria

### Staged secret

- **WHEN** a commit stages a file with a token.
- **THEN** the git hook fails and names the file and rule.

### Pull request

- **WHEN** a pull request opens.
- **THEN** the `gitleaks` job scans the full history and passes when it finds nothing.

### Rendered project

- **WHEN** a project renders.
- **THEN** `nix/packages.nix` lists `gitleaks` and `checks.yml` runs it.
- **AND** `.config/security/gitleaks.toml` is part of the render.

### Entry without a reason

- **WHEN** an entry has no description.
- **THEN** review rejects it.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

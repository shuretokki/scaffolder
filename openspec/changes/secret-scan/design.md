# Design

## Context

Root checks today are `reuse`, `typos`, `zizmor`, `lychee`, `actionlint` and `yamllint`.
Secrets live in SecretSpec and Bitwarden. Scanning only has to catch mistakes.

## Goals / Non-Goals

**Goals:**
- Catch a pasted token before it leaves the machine, and again in CI.
- Run on Linux, macOS and Windows.

**Non-Goals:**
- No secret rotation or revocation flow.
- No replacement for GitHub native secret scanning. It stays on where the plan allows it.

## Decisions

- **`gitleaks` over `ripsecrets`.** It has 31k stars, an MIT license and a push this week. `ripsecrets` has had no push since December 2025.
  Alternative: `trufflehog` verifies live secrets but carries the AGPL license.
  Alternative: `kingfisher` is active but young, with 1.3k stars.
- **Hook scans staged changes, CI scans history.** The hook stays fast. CI catches what a skipped hook lets through.
- **Empty allowlist.** Each entry needs a description of its false positive.

## Risks / Trade-offs

- Unchecked so far: whether devenv git-hooks ships a `gitleaks` hook, or whether the hook needs a custom entry.
- Unchecked so far: the release archive for Windows, and the license text in the repository.
- Entropy rules can flag lock files and hashes. List real false positives in the allowlist, each with a reason.
- Release archives pin a version. Each new release needs a new version and checksum.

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

- Checked on 2026-11-29: devenv git-hooks ships a `gitleaks` hook that scans staged changes. No custom entry is needed.
- Checked on 2026-11-29: nixpkgs holds `gitleaks` 8.30.1 under the MIT license. Devenv and CI both take it from nixpkgs, as for `rumdl`.
- Unchecked so far: the Windows route. The `windows-route` change decides how that platform installs the tool.
- Entropy rules can flag lock files and hashes. List real false positives in the allowlist, each with a reason.
- Release archives pin a version. Each new release needs a new version and checksum.

# Design

## Context

Root checks today are `reuse`, `typos`, `zizmor`, `lychee`, `actionlint` and `yamllint`.
Markdown prose has the `docs-guard` hook, which only binds Claude Code.

## Goals / Non-Goals

**Goals:**
- Check Markdown structure in CI and in git hooks.
- Run on Linux, macOS and Windows, because the template targets all three.

**Non-Goals:**
- No prose checks. `typos` and `docs-guard` keep that job.
- No auto-format on commit. Hooks only check.

## Decisions

- **`rumdl` over `markdownlint-cli2`.** It is one native binary with a TOML config, 90 rules, and Windows and macOS archives. `markdownlint-cli2` needs Node.
  Alternative: `mdformat` formats but does not lint.
- **Nixpkgs `rumdl`.** The owner chose this on 2026-11-29. Pins follow `flake.lock`, and Renovate refreshes them with the lock file. Version 0.3.3 sits in the devenv package set, and 0.3.2 sits in nixpkgs.
  Alternative: release archives with a checksum, as for `br`. Those give the newest version but need hand-made hashes on each bump.
- **Line length rule off.** Docs use one sentence per line. Paragraphs run long, which a length limit would flag.
- **Rule set starts from the defaults.** Each disabled rule needs a reason in `.rumdl.toml`.

## Risks / Trade-offs

- Started in February 2025, `rumdl` is at 0.3. Rule names and defaults may still change. Pin the version.
- GitHub shows its license as unrecognized. Read `LICENSE` before the first release archive lands in a template.
- `rumdl` differs from `markdownlint` in a few documented rules. Run it on this repository first and list the failures.
- Openspec files force one heading per requirement, which may trip heading rules.

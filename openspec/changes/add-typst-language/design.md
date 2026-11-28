# Design

## Context

Answer `languages` exists but only adds ignore and attribute fragments for Python. No language adds tools or checks yet. This change sets the pattern for later languages.
Rendered projects run checks in `devenv` hooks and in `checks.yml`. Owner rules already require `typos` and `lychee` on `.typ` files.

Research on 2026-11-29, nixpkgs versions in parentheses:
- **Compiler.** `typst` (0.15.1) is the only compiler.
- **Formatter.** `typstyle` (0.15.2) has `--check` and `--diff`. `typstfmt` is older and `tinymist` now prefers typstyle.
- **Linter.** `tinymist` (0.15.12) has a `lint` subcommand that takes one input file. Typst itself has no linter, and issue 151 is still open. `textlint-plugin-typst` is a prose linter and needs Node.
- **Bibliography tidy.** `bibtex-tidy` (1.14.0) formats, sorts and detects duplicates by DOI. `bibcop` ships with TeX Live and is not in nixpkgs. `biber --tool` renames fields to biblatex names, which breaks plain BibTeX. `hayagriva` (0.10.1) converts formats but does not lint.
- **DOI to BibTeX.** `doi2bib` 0.4.0 was last released in 2020. `doi2bib3` 1.8.1 is active, accepts DOIs, arXiv ids and URLs, and has batch mode. It has a GPL-3.0 licence. Neither is in nixpkgs.
- **Bibliography check with network.** `Bib-Check` compares entries against Crossref and OpenAlex. It is young and Python only.

## Goals / Non-Goals

**Goals:**
- Give a Typst project the same checks as the other languages, locally and in CI.
- Keep `.bib` files tidy and reproducible from DOIs.

**Non-Goals:**
- Converting `.bib` to Hayagriva YAML. Typst reads both formats.
- Spell checking prose beyond `typos`.
- Citation ledgers. Those belong to an owner-local hook and stay out of the template.
- Typst packages and templates for a given college.

## Decisions

- **Formatter and linter from nixpkgs.** `typstyle` and `tinymist` give a check mode and a lint mode without an extra runtime. Alternative: `typstfmt`, rejected because it is the older formatter.
- **Lint each document by path.** `tinymist lint` takes one file. Projects without `typst.toml` list their entry files in one place, the `devenv.nix` script `typst-check`. Hook and CI job both call that script.
- **Tidy with `bibtex-tidy`.** Version 1 modifies files in place by default. Hooks run it with `--no-modify` and compare output with the file. The owner confirmed `bibtex-tidy` for the BibTeX format on 2026-11-29. Alternative: `bibcop`, rejected because nixpkgs lacks it.
- **Flags follow the help text.** Task 1.1 reads `--help` of each tool and fixes the exact flags before any file is written.
- **`doi2bib3` through `uvx`.** The tool has no nix package and the owner already uses `uvx` for other tools. Script `bib` pins an exact version. Alternative: package it with `buildPythonApplication`, which costs more upkeep than a small script justifies.
- **GPL tool is a separate process.** The template stays Apache-2.0 because it only runs `doi2bib3` and does not link it.
- **One job in `checks.yml`.** That job uses the same `nix shell` pattern as the lint job and needs no new setup action.

## Risks / Trade-offs

- `tinymist lint` may need fonts or packages from the network. Mitigation: task 2.2 tests it in CI and records the result.
- `tinymist lint` is young and its rules change between releases. Mitigation: the lockfile pins the version, and Renovate raises the update.
- `uvx` downloads on first use. Mitigation: the script prints a clear error when `uv` is missing.
- `bibtex-tidy` in no-modify mode rewrites sort order the owner may not want. Mitigation: task 2.3 fixes a conservative flag set, with sorting off.

## Open Questions

- Whether to add `Bib-Check` as an optional online check later.

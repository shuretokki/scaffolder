# Proposal

## Why

Several of the owner's projects are college documents written in Typst. Today `languages` offers only Python and adds no checks. Typst projects need a compiler, a formatter, a linter and a bibliography workflow from its first commit.

## What Changes

- Add `Typst` to the `languages` choices in `copier.yml`.
- When selected, `devenv.nix` gains `typst`, `typstyle` and `tinymist`, plus `bibtex-tidy`. All four come from nixpkgs.
- Git hooks run `typstyle --check` on `.typ` files and `bibtex-tidy` in no-modify mode on `.bib` files.
- `checks.yml` gains a `typst` job that compiles each document, runs `tinymist lint` and checks formatting.
- `typos` and `lychee` already scan `.typ` and `.bib` files. This change adds the exclusions that a bibliography needs.
- Add a `bib` devenv script that wraps `doi2bib3`. It appends an entry for a DOI to `refs.bib`, then tidies the file.
- Add `parts/gitignore/typst.gitignore` and a `.gitattributes` block that marks `.pdf` as binary.
- Add tests for render, update and removal of the language.

## Capabilities

### New Capabilities
- `typst-language`: a rendered project that picks Typst compiles its documents, formats and lints the sources, and keeps a tidy bibliography.

### Modified Capabilities
- None.

## Impact

- `copier.yml`, `template/devenv.nix.jinja`, `template/.github/workflows/`, `template/.gitattributes.jinja`, `template/.gitignore.jinja` and a new `parts/gitignore/typst.gitignore`.
- New tests under `tests/`.
- Projects that never pick Typst render the same files as today.
- `doi2bib3` is not in nixpkgs. Script `bib` runs it through `uvx`, which needs `uv` in the shell.

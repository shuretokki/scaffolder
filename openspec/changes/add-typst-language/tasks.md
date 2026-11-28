# Tasks

## 1. Pick the commands

- [ ] 1.1 Read `--help` of `typst compile`, `typstyle`, `tinymist lint` and `bibtex-tidy`, then record the exact flags in `design.md`.
- [ ] 1.2 Build a sample document with a `.bib` file in a scratch folder and confirm each command runs offline.
- [ ] 1.3 Run `uvx doi2bib3` on one DOI and pin the version that works.

## 2. Add the language to the template

- [ ] 2.1 Add the `typst` choice to `copier.yml` and verify `copier copy` offers it.
- [ ] 2.2 Add packages, scripts `typst-check` and `bib`, and git hooks to `template/devenv.nix.jinja`. Verify the hooks pass on the sample.
- [ ] 2.3 Add `parts/gitignore/typst.gitignore` and the `.gitattributes` block, and verify the render includes them only for Typst.
- [ ] 2.4 Add the `typst` job to `template/.github/workflows/checks.yml` with pinned actions and `contents: read`, then run `zizmor`, `pinact` and `actionlint` on the render.
- [ ] 2.5 Add the `.typ` and `.bib` exclusions for `typos` and `lychee`, and verify both pass on the sample.

## 3. Test

- [ ] 3.1 Add a render test for both answers and verify Typst files appear and disappear.
- [ ] 3.2 Add an update test that adds Typst later and verify only Typst files change.
- [ ] 3.3 Break the sample on purpose (bad format, bad bibliography, lint warning) and verify each check fails.

## 4. Ship

- [ ] 4.1 Update this repository's `README` section on languages once sc-l83 lands.
- [ ] 4.2 Run the pre-merge docs check, then merge on the owner's word.

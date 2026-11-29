## 1. Research (gate)

- [ ] 1.1 Read the `bd` release assets and note whether each archive has a checksum file.
- [ ] 1.2 Import a copy of this repository's issues into `bd`, and compare the counts.
- [ ] 1.3 Test `bd init --skip-agents` in a scratch folder, and list every file it writes.
- [ ] 1.4 Test `bd` on Windows through `mise`.
- [ ] 1.5 Decide the sync route between `bd dolt push` and a committed JSONL export.
- [ ] 1.6 Record the results in `design.md` and ask the owner for a go or no-go.

## 2. Build (blocked until 1.6 says go)

- [ ] 2.1 Pin `bd` in the generated `devenv.nix` and `mise.toml`.
- [ ] 2.2 Replace the `br` lines of the management module and its Windows workaround.
- [ ] 2.3 Add the sync recipe, the `.gitignore` and `REUSE.toml` entries.
- [ ] 2.4 Update the guide text and the tests that name `br`.
- [ ] 2.5 Move this repository's issues, then Musubi's.

## 3. Check the work

- [ ] 3.1 Run the full suite.
- [ ] 3.2 Update owner rule 16 and record the verdict in the findings.

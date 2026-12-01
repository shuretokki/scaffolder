## Context

`br` and `bd` do not share a live `.beads` folder. `bd` stores data in an embedded Dolt database, and `.beads/issues.jsonl` is only an export that `export.auto` writes.

## Decisions

- **Install from nixpkgs.** `pkgs.beads` is 1.3.4 in the pinned devenv nixpkgs and covers every Nix platform. This drops the per-platform checksum table of `br`.
- **Pin Windows through `mise`.** Release `v1.3.4` of `gastownhall/beads` ships `windows_amd64.zip`, so `mise.toml` uses the `github:` backend.
- **Keep both pins equal.** The `mise` pin follows the version of `pkgs.beads`, because one `bd` version should run on every platform.
- **Skip agent files and hooks at init.** `--skip-agents` keeps the guide as the single agent file, and `--skip-hooks` leaves the pre-commit setup to `devenv` and `prek`.
- **Keep the export on.** `bd config set export.auto true` writes `.beads/issues.jsonl`, which the repository hooks read.
- **Migrate by import.** Move the old folder aside, run `bd init` with prefix `sc`, run `bd import`, and compare counts. Keep the old JSONL until the comparison passes.

## Risks

- `bd` export is throttled to once per 60 seconds, so a script that reads the JSONL right after a write may see stale data. Run `bd export -o .beads/issues.jsonl` for a forced write.
- Dolt storage needs more disk than SQLite.

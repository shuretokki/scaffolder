# Design

## Context

Devenv does not run natively on Windows. Its own guide sends Windows users to WSL2.
Question `platforms` offers `windows` today, and no file reacts to the answer.
Tools checked on 2026-11-29: `typos`, `zizmor`, `actionlint`, `lychee`, `pinact`, `gitleaks` and `just` have an `aqua` entry in the `mise` registry. `yamllint` and `copier` have a `pypi` entry.
Release archives for Windows exist for `br` 0.7.6 (`windows_amd64.zip`) and `okf-rs` 0.8.0 (`x86_64-pc-windows-msvc.zip`).
`mise lock` resolved both through the `github:` backend for `windows-x64`, `linux-x64` and `macos-arm64`, each with a checksum (checked 2026-11-29). It resolves the archives only. No install ran on Windows.

## Goals / Non-Goals

**Goals:**
- Let a contributor on Windows install the tools, run the checks and see CI pass without Nix.
- Keep Linux and macOS on devenv.

**Non-Goals:**
- No replacement of devenv on Linux and macOS.
- No Windows support for `devenv.nix` scripts, services or processes.
- No Windows build of project code. Language changes own that.

## Decisions

- **WSL2 with devenv stays the first choice.** It gives Windows users the same environment as everyone else. Native setup exists for machines where WSL2 is not allowed.
- **`mise` pins the non-Nix tools.** One `mise.toml` lists each tool and version, with a lock file. `br` and `okf-rs` use the `github:` backend. It installs from release archives and verifies checksums.
  Alternative: `pixi` locks conda-forge packages. It lacks `br` and `okf-rs`, and a second package ecosystem adds cost.
  Alternative: `scoop` or `winget` manifests. They cannot pin versions per project.
  Alternative: `cargo-binstall`. It needs Rust installed first, and no check of its Windows support ran.
- **`just` holds the shared recipes.** `check`, `lint` and `init` live in one `justfile` that runs in PowerShell and in a POSIX shell. Devenv `scripts` call the same recipes where Nix exists.
  Alternative: `mise` tasks. They are simpler but tie recipes to one tool. Machines that skip `mise` still run a `justfile`.
- **`prek` runs the commit hooks without Nix.** A committed `.pre-commit-config.yaml` uses `language: system` entries that call the tools on `PATH`.
  Alternative: `lefthook`. It is a second hook format next to devenv git-hooks.
- **Render by platform.** `windows` in `platforms` switches on the job. Other answers leave `checks.yml` as it is today.

## Risks / Trade-offs

- Tool versions live in `devenv.nix` and `mise.toml`. They drift unless a check compares them.
- Unchecked so far: `reuse` through `pypi:reuse` on Windows, and `openspec` through `npm:`, which needs Node.
- Unchecked so far: whether `devenv` already writes a `.pre-commit-config.yaml` that clashes with the committed file.
- Unchecked so far: the pinned SHA and release of `jdx/mise-action`.
- Windows runners differ in line endings and shell. `.gitattributes` already forces `eol=lf`, and each recipe must avoid POSIX-only syntax.
- Each new tool release needs a version bump in two files.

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
- **The `justfile` uses the native `just` feature set.** Owner asked on 2026-11-29 for most of the features in just 1.59 (nixpkgs). Task 2.1 first reads `just --help` and the manual, then fixes the exact list. Planned use:
  - Settings: `set shell` for POSIX, `set windows-shell` for PowerShell, `set export` and `set positional-arguments`.
  - Attributes: `[group]`, `[doc]`, `[private]`, `[confirm]` on destructive recipes, `[no-cd]`, `[parallel]` for independent checks, and `[windows]`, `[unix]`, `[linux]` or `[macos]` where a recipe differs by OS.
  - Functions: `require()` and `which()` for missing-tool messages, `os()` and `arch()`, `justfile_directory()` and `semver_matches()` for the version drift check.
  - Structure: dependencies with arguments, aliases, and a default recipe that lists recipes.
  - Structure: a `[script]` recipe for logic that is hard to write in one shell.
  - Structure: a module (`mod`) for tracker recipes that render only when `tracker_tools` is on.
  - Alternative: a minimal justfile with three recipes. Owner rejected it. Its features would stay untested on Windows.
- **`just hooks` installs a plain Git hook.** The recipe writes `.git/hooks/pre-commit`, which runs `just lint actionlint`. That mirrors the devenv hooks without `reuse`, which has no Windows build.
  This adds no tracked file, since Git does not track `.git/hooks`. Devenv keeps its own hook, because the recipe refuses to replace a hook that it did not write.
  Alternative: `prek` with a committed `.pre-commit-config.yaml`. Devenv owns a symlink at that path and would clash with a tracked file.
  Alternative: `lefthook`. It is a second hook format next to devenv git-hooks.
- **`just drift` compares installed versions with `mise.toml`.** The recipe runs `<tool> --version` for each pinned tool and compares the result with the pin.
  Major or minor mismatches fail the recipe. Patch mismatches print a warning, because nixpkgs lags the release by days. On 2026-11-29 Nix has `uv` 0.13.7 and `mise.toml` pins 0.13.10.
  Rendered projects check only the tools in their own `mise.toml`, since the recipe reads that file. It runs on Unix inside a devenv shell and is not a required CI check.
  Alternative: compare only the literal pins in `devenv.nix`. It covers `okf-rs` alone.
- **Render by platform.** `windows` in `platforms` switches on the job. Other answers leave `checks.yml` as it is today.

## Risks / Trade-offs

- Tool versions live in `devenv.nix` and `mise.toml`. They drift unless a check compares them.
- Unchecked so far: `reuse` through `pypi:reuse` on Windows, and `openspec` through `npm:`, which needs Node.
- Checked: `devenv` writes `.pre-commit-config.yaml` as a symlink into the Nix store. This plan avoids a tracked file at that path.
- Unchecked so far: the pinned SHA and release of `jdx/mise-action`.
- Windows runners differ in line endings and shell. `.gitattributes` already forces `eol=lf`, and each recipe must avoid POSIX-only syntax.
- Each new tool release needs a version bump in two files.

## Build findings

Checked on 2026-11-29 with mise 2026.10.17 on Linux. All listed tools resolve to Windows entries in `mise.lock`, except `reuse`.

- `pipx:reuse@6.2.0` fails. PyPI holds one wheel for 6.2.0, and it targets CPython 3.10 on Linux only. `mise` blocks source builds. No Windows install can work.
- `reuse` stays in `devenv.nix` only. Windows contributors rely on the Linux `reuse` job in CI, or on WSL2.
- Tool `okf-rs` resolves to the GNU Linux build. That build does not start on NixOS, which has no generic linker. Windows and macOS are unaffected.
- Tasks 1.2 and 1.3 stay open until a Windows runner installs the tools.

## Justfile feature list

Fixed on 2026-11-29 from the just manual for 1.59.0. Tested on Linux only.

- Settings: `minimum-version`, `default-list`, `lazy`, `export`, `ignore-comments`, and `shell` with `[unix]` and `[windows]` attributes. Setting `windows-shell` is deprecated in 1.59.
- Attributes: `[group]`, `[parallel]`, `[confirm(PROMPT)]`, `[unix]`, `[windows]`, `[no-cd]` and `[arg]` with `pattern` and `help`.
- Functions: `require`, `os`, `arch`, `env` and `justfile_directory`.
- Structure: aliases, a module (`tracker.just`), variadic parameters and parameters with defaults, and dependencies.
- Not used: `[script]`, `[cache]` and `lists`. Unstable features stay off. Script recipes wait for the drift check in task 3.3.
- Result on Linux: `just check`, `lint`, `doctor`, `tracker::ready` and `tracker::validate` pass. Invalid change names fail the `[arg]` pattern. `clean` asks before it deletes. `just --fmt --check` passes.
- Finding: `yamllint .` scanned generated files. `.devenv/` and `.pre-commit-config.yaml` now sit in the ignore list.

## Windows run findings

First Windows CI run on 2026-11-29 (run 46185610106).

- Tool `mise` installs all eleven tools and `uv` on `windows-latest`. Task 1.2 stays open because `reuse` has no Windows install.
- Tool `pipx:yamllint` needs `uv` 0.12.10 or newer. That requirement added `uv` to the tool list.
- Setting `positional-arguments` breaks PowerShell. Command `pwsh -Command` appends the recipe name to each line. Command `pinact --version` therefore received the extra word `doctor`.
- No recipe reads `$1`. That allowed removing the setting.
- Tool `br` 0.7.6 installs on Windows and runs with `--no-db`. Command `br ready` overflows its stack in thread `main` when it creates the database.
- Variable `RUST_MIN_STACK` has no effect, because it sizes spawned threads only. Recipe `tracker::ready` runs `br --no-db ready` on Windows, and CI run 46189777281 passes.
- Commands that open the database, such as `br create` and `br sync`, may crash on Windows. Nobody has run them there yet.
- Command `br init` works on Windows in a fresh folder (run 46191795662). Stack overflow appears only when `br ready` builds the database from a committed `.beads` folder.
- Tool `openspec` installs through the `npm:` backend of `mise`, but `openspec init` fails on Windows with `Cannot find package 'ora'`. Package install under `D:\mise\installs\npm-fission-ai-openspec` is incomplete.
- Cause of the `openspec` failure: the Windows runner restored a `mise-action` cache with `tar.exe` (run 46191795662). That restore drops or breaks the NTFS junctions of the embedded `aube` layout, and Node then cannot resolve `ora`. This matches mise issues 14417 and 12400.
- Fix: mise pull request 15425 treats broken links as missing and reinstalls the tree. Releases from v2026.11.3 on carry it. Workflows now pin mise 2026.11.14, the latest release on 2026-11-29.
- Check: the first run on a new key misses the cache. Run two on the same key restores it and exercises the fix.
- Result on 2026-11-29 (run 46192316031, second attempt, cache restored): `br init`, `openspec init --tools none` and `okf-rs init --no-agent-files` all pass on Windows through `just tracker::init`. Recipes `check` and `lint` run in PowerShell in the same job.
- Task 1.2 stays open. Tool `reuse` has no Windows install through `mise`, and CI runs it on Linux.

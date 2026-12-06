## Context

Just selects the shell per OS. Recipes that need filesystem operations or version handling can instead use the same Python interpreter command on both platforms.

## Decisions

- Run the scripts with `uv run --script`. Use the Nix-provided `reuse` when available and otherwise run a pinned REUSE release in an isolated uv environment.
- Resolve the hook location through Git and keep the ownership marker so local hooks can be installed again safely.
- Read version pins as TOML, including tool tables with a `bin` override. Account for executable names that differ from their package names.
- Keep `drift` in renders that include the mise configuration. Keep module recipes shared across platforms.

## Context

Just resolves a module's working directory from its file location. The management and agent commands need to run from the project root after the move.

## Decisions

- Set the working directory in each module and load enabled modules by path.
- Use the same shell build in Scaffolder and Docker-enabled renders. Keep the Linux check, engine selection, temporary build context, and locked Nix inputs.
- Run issue closure as a Python script through uv. Pass issue IDs as arguments, sync only the requested IDs with `--prefer-local`, then read the local and linked remote states. A command failure or an unconfirmed closure fails the recipe.

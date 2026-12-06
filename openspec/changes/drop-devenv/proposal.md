## Why

Copier renders without setup tasks. The remaining development shell and checks can run from the flake and the existing hook installer. See [issue #103](https://github.com/shuretokki/scaffolder/issues/103).

## What Changes

- Make `nix develop` the Nix entry point for the template and rendered projects. Keep the repository's Python/uv and Copier shells.
- Move all six pre-commit checks to the hook installed by `just hooks`.
- Build the contributor image and the shell from the same package list and upstream nixpkgs pin.

## Capabilities

### Modified Capabilities

- `rendered-toolchain`: Render a flake shell and one staged pre-commit hook installer.
- `web-language`: Add Node.js and Bun to the shared Nix package list when Nuxt is selected.
- `markdown-structure-check`: Run rumdl on staged Markdown.
- `secret-scan`: Keep the staged Gitleaks scan and the history scan in CI.
- `clean-recipe`: Drop the obsolete cache directory from cleanup.
- `docker-development`: Build the contributor image directly from locked upstream nixpkgs.

## Impact

Nix contributors enter the shell with `nix develop` or nix-direnv and run `just hooks` after setup. Native Windows contributors continue to use mise.

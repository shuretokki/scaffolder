## Why

Copier setup tasks require Nix, network access, and template trust. They prevent a native Windows render. See [issue #98](https://github.com/shuretokki/scaffolder/issues/98).

## What Changes

- Ship the four license texts with the template and remove its setup tasks.
- Use `just pm init` and `just agents init` after rendering when their integrations are enabled.
- Run the full template test suite in Windows CI.

## Capabilities

### Added Capabilities

- `task-free-render`: Copier renders a project with its license texts and leaves initialization to explicit recipes.

## Impact

- New projects can render on Linux and Windows with Copier and Git.
- Updates from older task-enabled revisions need a one-time Copier compatibility command.

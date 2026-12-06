## Context

Copier currently downloads licenses and initializes the management and agent integrations. The management module already exposes the three initialization commands as `just pm init`.

## Decisions

- Copy the existing SPDX license texts into `template/LICENSES/`.
- Add `just agents init` with the same dotagents command used by the old task.
- Replace the Podman render test with host-side coverage. Make regular tests exercise the task-free copy and update paths.
- Document Copier's one-time `--trust --skip-tasks` flags for projects whose previous template revision still declares tasks.

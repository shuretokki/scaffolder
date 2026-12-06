# Tasks

## 1. Package and image layout

- [x] 1.1 Share the package lists and preserve the Copier selections. Verify default and Docker-enabled renders.
- [x] 1.2 Document the new image and builder names in the contributor instructions.
- [ ] 1.3 Verify that the Linux image builds and runs offline checks as uid 1000.

## 2. Management cleanup

- [x] 2.1 Remove the unused integration and verify a management-enabled render includes the Beads and OpenSpec configuration without the removed tool.

## 3. Integration checks

- [x] 3.1 Run the Scaffolder `just check` recipe on Windows.
- [ ] 3.2 Run the full Copier test suite with devenv available for the setup tasks.

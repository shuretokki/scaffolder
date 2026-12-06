## 1. Migrate the Nix entry point

- [x] 1.1 Share the package list between the shells and images, retain the repository's test and Copier routes, and switch direnv to the flake.
- [x] 1.2 Remove obsolete files, caches and exclusions. Update the contributor instructions and the test workflow.

## 2. Preserve pre-commit checks

- [x] 2.1 Run REUSE, typos, actionlint, yamllint, rumdl and staged Gitleaks from the existing hook installer.
- [x] 2.2 Cover staged changes and the new shell wiring in the template tests.

## 3. Verify

- [x] 3.1 Run the Just checks and the full Python test suite.
- [x] 3.2 Check the repository flake, enter a rendered shell and build a rendered contributor image.

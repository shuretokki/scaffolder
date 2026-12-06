## Context

Both flakes delegate the development shell to devenv. Its git-hooks integration isolates staged changes and passes matching filenames to each linter.

## Decisions

- Use `pkgs.mkShell` with the same package list that builds the optional contributor image. Pin the upstream nixpkgs revision already in the lock instead of the wrapper. Leave existing downstream lock files under the project owner's control.
- Run Prek from the hook installed by `just hooks`. Prek hides unstaged edits while passing staged paths to the linters. REUSE checks the project and Gitleaks reads the staged Git diff directly.
- Keep the existing protection for hooks written by another installer. Contributors upgrading from an older release can remove the obsolete hook before running the installer.

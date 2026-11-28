## 1. Test copier update flows

- [ ] 1.1 Render a project, add a platform with `copier update`, and check the diff.
- [ ] 1.2 Add a language the same way, and run `nix develop` on a rendered flake.
- [ ] 1.3 Use the absolute template path in every test.

## 2. Add the template toolchain

- [x] 2.1 Build the `template-toolchain` change from its own tasks.

## 3. Add the Windows route

- [ ] 3.1 Write a proposal for the non-Nix route, the Windows CI job and a `justfile` for recipes that run on every platform.
- [ ] 3.2 Build the route from that proposal.

## 4. Write the README

- [ ] 4.1 Follow the standard-readme structure in the google-dev-docs style.
- [ ] 4.2 Add the `lychee` check to CI, the `.claude/` regeneration note, and the Linux filesystem note.
- [ ] 4.3 Add the CC BY-SA note for the code of conduct.

## 5. Apply the template to learn-github-actions

- [ ] 5.1 Render the template into the repository.
- [ ] 5.2 List the linters each language needs, and fix what the render misses.
- [ ] 5.3 Confirm the community files render on GitHub.

## 6. Give the verdict on the trackers

- [ ] 6.1 Record in the findings whether `br` and `okf-rs` earned their cost.
- [ ] 6.2 Update the rule in the owner's global guide.

## 7. Add the Markdown lint

- [ ] 7.1 Build the `markdown-lint` change from its own tasks, after `template-toolchain` merges.

## 8. Add checks to the config repository

- [ ] 8.1 Build the `claude-config-checks` change from its own tasks.

## 9. Add the secret scan

- [ ] 9.1 Build the `secret-scan` change from its own tasks.

## 10. Add the issue triage rules

- [ ] 10.1 Build the `issue-triage` change from its own tasks.

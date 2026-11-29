## 1. Build the recipe

- [x] 1.1 Add per-language folder lists to `template/justfile.jinja` for `python` and `nuxt`.
- [x] 1.2 Render a `[windows]` version of `clean` only when a language adds folders.
- [x] 1.3 Put the folder names into the confirmation prompt.
- [x] 1.4 Mirror the change in the repository `justfile`.

## 2. Tests

- [x] 2.1 Add render tests for `linux`, `windows` and each language combination.
- [x] 2.2 Run `just --unstable --fmt --check` on each rendered `justfile`.
- [x] 2.3 Run the full suite and fix each failure.

## 3. Check the work

- [ ] 3.1 Run `just clean` in a rendered Nuxt project and confirm that the folders disappear.
- [x] 3.2 Run the pre-merge docs check, then merge.

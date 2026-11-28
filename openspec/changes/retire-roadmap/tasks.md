## 1. Add the order to br

- [x] 1.1 List the open issues with `br list` and confirm each priority matches the order in the `roadmap` change.
- [x] 1.2 Add `br dep add` edges for each wait, starting with the Windows route before the README.
- [x] 1.3 Retitle each issue without the `roadmap:` prefix and keep its description.
- [x] 1.4 Clear the external reference that points at `openspec/changes/roadmap`.
- [x] 1.5 Run `br dep cycles` and `br ready`, then flush with `br sync --flush-only`.

## 2. Check the guards

- [x] 2.1 Remove `roadmap_problems` and its group check from `tracker-guard` in the `.claude` repository.
- [x] 2.2 Remove the `roadmap` exception from `change-guard`.
- [x] 2.3 Run both hooks against this repository and confirm they report no roadmap group.

## 3. Run the archive

- [x] 3.1 Run `openspec archive roadmap --skip-specs` after the hook pull request merges.
- [x] 3.2 Confirm `openspec/specs/` holds no `backlog-order` and the folder sits under `changes/archive`.
- [ ] 3.3 Run the pre-merge docs check, then merge the pull request on the owner's word.

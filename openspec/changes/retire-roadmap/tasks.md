## 1. Add the order to br

- [ ] 1.1 List the open issues with `br list` and confirm each priority matches the order in the `roadmap` change.
- [ ] 1.2 Add `br dep add` edges for each wait, starting with the Windows route before the README.
- [ ] 1.3 Retitle each issue without the `roadmap:` prefix and keep its description.
- [ ] 1.4 Clear the external reference that points at `openspec/changes/roadmap`.
- [ ] 1.5 Run `br dep cycles` and `br ready`, then flush with `br sync --flush-only`.

## 2. Check the guards

- [ ] 2.1 Remove `roadmap_problems` and its group check from `tracker-guard` in the `.claude` repository.
- [ ] 2.2 Remove the `roadmap` exception from `change-guard`.
- [ ] 2.3 Run both hooks against this repository and confirm they report no roadmap group.

## 3. Run the archive

- [ ] 3.1 Run `openspec archive roadmap --skip-specs` after the hook pull request merges.
- [ ] 3.2 Confirm `openspec/specs/` holds no `backlog-order` and the folder sits under `changes/archive`.
- [ ] 3.3 Run the pre-merge docs check, then merge the pull request on the owner's word.

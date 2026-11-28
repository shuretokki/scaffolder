## 1. Set the labels

- [ ] 1.1 Create the labels `triage`, `accepted` and `declined` in this repository with `gh label create`.
- [ ] 1.2 Record the `gh-<number>` reference form in the README plan of `roadmap` group 4.

## 2. Add the issue form

- [ ] 2.1 Add `template/.github/ISSUE_TEMPLATE/request.yml` with goal, current behavior and files affected.
- [ ] 2.2 Set the label `triage` in the form header.
- [ ] 2.3 Check that `actionlint` and `yamllint` pass on the rendered file.

## 3. Add the session reminder

- [ ] 3.1 Add the read-only `gh issue list --label accepted` call to `tracker-start.py` in the `.claude` repository.
- [ ] 3.2 Compare the numbers with `external_ref` in `.beads/issues.jsonl` and list the unmapped ones.
- [ ] 3.3 Test with a scratch repository that has an accepted issue and no `br` issue.

## 4. Keep automation out

- [ ] 4.1 Add a check or a note to the README that workflows must not write from issue text.

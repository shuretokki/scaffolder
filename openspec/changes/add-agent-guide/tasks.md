## 1. Choose the format

- [x] 1.1 Research the guide file names that agents read today, and compare at least three on adoption and upkeep. Result: see the file name section of the design.
- [ ] 1.2 Record the choice in `design.md` and close the open questions with the owner.

## 2. Write the template

- [ ] 2.1 Add `template/AGENTS.md.jinja` with the six sections and conditionals on `platforms`, `languages` and `tracker_tools`.
- [ ] 2.2 Add the REUSE entry for the new file.
- [ ] 2.3 Add a README line that names the guide and the `copier update` refresh.

## 3. Test it

- [ ] 3.1 Add a render test for the default answers and for each section toggle.
- [ ] 3.2 Add the drift test that resolves each named command in the rendered project.
- [ ] 3.3 Add the scan test for local paths and `.local.` names.

## 4. Check the work

- [ ] 4.1 Run `typos`, `lychee` and the docs check on the guide.
- [ ] 4.2 Render the template for learn-github-actions and read the guide as a new contributor.

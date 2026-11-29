## 1. Choose the format

- [x] 1.1 Research the guide file names that agents read today, and compare at least three on adoption and upkeep. Result: see the file name section of the design.
- [x] 1.2 Record the choice in `design.md` and close the open questions with the owner.

## 2. Write the template

- [x] 2.1 Add `template/AGENTS.md.jinja` with the six sections and conditionals on `platforms`, `languages` and `tracker_tools`.
- [x] 2.2 Add the routing table to `AGENTS.md.jinja`, with one line each for adding a recipe, a package and a language dependency.
- [x] 2.3 Extend `template/.github/CONTRIBUTING.md.jinja` with a project section, and add parts files for `windows` and `nuxt`.
- [x] 2.4 Add a how-to-extend comment to the generated `devenv.nix`, `justfile` and `mise.toml`.
- [x] 2.5 Add the REUSE entries for the new files.
- [x] 2.7 Cut `AGENTS.md` to a pointer, move the commands, routing table and tracker rules into `.github/CONTRIBUTING.md`, and word the tools section for users without Nix.
- [ ] 2.6 Add a README line that names both files and the `copier update` refresh.

## 3. Test it

- [x] 3.1 Add a render test for the default answers and for each section toggle.
- [x] 3.2 Add the drift test that resolves each named command in the rendered project.
- [x] 3.3 Add the scan test for local paths and `.local.` names.
- [x] 3.4 Extend the drift test to the routing table. It checks that each routed file exists in the render.

## 4. Check the work

- [ ] 4.1 Run `typos`, `lychee` and the docs check on the guide.
- [ ] 4.2 Render the template for learn-github-actions and read the guide as a new contributor.

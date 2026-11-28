## 1. Research

- [x] 1.1 Read the devenv options for JavaScript and bun, and the Nuxt checks.
- [ ] 1.2 Confirm the `nix shell` package names `bun` and `nodejs-slim` in nixpkgs.

## 2. Build

- [ ] 2.1 Add `Web (Nuxt, bun)` to `languages` in `copier.yml`.
- [ ] 2.2 Add `parts/gitignore/web.gitignore` and `parts/gitattributes/web.gitattributes`, and include them in the two templates.
- [ ] 2.3 Add the `languages.javascript` block to `template/devenv.nix.jinja` for `web`.
- [ ] 2.4 Add the guarded `web` job to `template/.github/workflows/checks.yml.jinja`.
- [ ] 2.5 Exclude `node_modules`, `.nuxt` and `.output` in the `typos`, `yamllint` and `lychee` settings.

## 3. Test

- [ ] 3.1 Render with `web` and check the five rendered files.
- [ ] 3.2 Render without `web` and check that the output matches today.
- [ ] 3.3 Add the update test for adding `web`, and widen the allowed file set.

## 4. Check the work

- [ ] 4.1 Run the repository checks, `actionlint` and `zizmor` on the rendered workflow.

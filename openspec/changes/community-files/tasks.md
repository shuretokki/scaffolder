# Tasks

## 1. Template files and licence credit

- [x] 1.1 Add the `conduct_contact` question to `copier.yml` with help text and no default. Verify that `copier copy` with `-d conduct_contact=conduct@example.org` renders without a prompt.
- [x] 1.2 Add `template/.github/CODE_OF_CONDUCT.md.jinja` from the 3.0 text. Put `{{ conduct_contact }}` in the reporting section and remove the `[NOTE: ...]` markers. Verify that the rendered file has no `NOTE:` and names the contact once.
- [x] 1.3 Add the CC-BY-SA-4.0 `override` annotation to `REUSE.toml` and run `reuse download CC-BY-SA-4.0`. Verify that `reuse lint` exits 0 and reports this file as CC-BY-SA-4.0.
- [x] 1.4 Add `template/.github/CONTRIBUTING.md.jinja`, short, in the nixpkgs structure, with the project name and a link to the code of conduct. Verify that the rendered file passes `typos` and `lychee --offline`.
- [x] 1.5 Add `template/.github/SECURITY.md`. Verify that it names the Security tab and the "Report a vulnerability" button.

## 2. Update flow and wrap-up

- [x] 2.1 Render a project from the previous commit and run `copier update -d conduct_contact=conduct@example.org`. Verify that the three files appear and nothing else changes.
- [ ] 2.2 Record the result in `FINDINGS.local.md`, close sc-395 in `br`, and open the pull request. Verify that the four required checks pass on it.

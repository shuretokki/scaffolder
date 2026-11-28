# Proposal

## Why

Projects rendered from this template have issue forms and a pull request template, but no code of conduct, contribution guide or security policy.
GitHub lists these files in its community profile. Contributors look for them before they open an issue.
Adding them now means every new project starts with the full set, and existing projects can pick them up through `copier update`.

## What Changes

- Add `template/.github/CODE_OF_CONDUCT.md.jinja`, the Contributor Covenant 3.0 text with its reporting section filled from a new copier question.
- Add `template/.github/CONTRIBUTING.md.jinja`, a short guide adapted from the nixpkgs structure.
- Add `template/.github/SECURITY.md`, which sends reporters to GitHub private vulnerability reporting.
- Add the copier question `conduct_contact`, the address or link where people report a violation.
- Add a REUSE entry so the Contributor Covenant text carries CC-BY-SA-4.0 while the other two files keep the MIT credit.

## Capabilities

- New capability `community-health-files`: the code of conduct, contribution guide and security policy that every rendered project receives, with their contact input and licence credit.
- No existing capability changes.

## Impact

- `copier.yml` gains one question, so `copier update` asks it once for existing projects.
- `REUSE.toml` gains one entry, and `reuse lint` must still pass.
- Contributor Covenant text is CC BY-SA 4.0. Rendered projects keep that licence on the file, and edits to the text stay under the same licence.
- This change leaves out `CODEOWNERS`, `FUNDING.yml`, `SUPPORT.md` and any governance file.

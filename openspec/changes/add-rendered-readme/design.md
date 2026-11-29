## Context

This repository README uses the upstream standard-readme maximal template (MIT, RichardLitt/standard-readme). Rendered projects have no README today.
Rendered projects have different needs. They are new, they hold no API and they often have no users yet.

## Goals / Non-Goals

**Goals:**
- Give every rendered project a README that passes the repository lint checks.
- Fill the README from answers only. No placeholder text stays in a render.

**Non-Goals:**
- Writing project-specific content such as usage or an API section.
- Replacing a README that a project already has.

## Decisions

### Upstream base
Copy `example-readmes/minimal-readme.md` from the upstream repository. It holds the title, the short description, Install, Usage, Contributing and License.
Standard-readme requires only those sections for a small project.

### Filled sections
- Title: `project_name`.
- Short description: `description`.
- Install: the `devenv shell` route, and the `mise` route when `windows` is in `platforms`.
- Usage: `just --list` and `just check`.
- Contributing: a link to `.github/CONTRIBUTING.md` and `.github/CODE_OF_CONDUCT.md`.
- License: the Apache-2.0 identifier and `copyright_holder`, with a link to `REUSE.toml`.

### Keep on update
Add `README.md` to `_skip_if_exists` in `copier.yml`. Copier renders the file when it is absent and leaves it alone afterwards.
This protects text that a project writes itself, such as the Musubi README.

### Licence annotation
Add `README.md` to the Apache-2.0 override list in `template/REUSE.toml.jinja`, next to `AGENTS.md`.

### Style
GOV.UK style governs the text: sentences under 25 words, numbered steps and no Latin abbreviations.

## Risks / Trade-offs

- Long `description` answers break the 120-character rule. Copier validators reject them at the question.
- README text covers only the answers. Owners must extend it.

## Open Questions

- None.

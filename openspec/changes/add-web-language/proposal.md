## Why

Musubi, the hackathon project, is a Nuxt web app that uses bun. `languages` offers only Python, and it adds no tools. Rendered web projects need bun in their shell, ignore rules for Nuxt output, and a check job from its first commit.

## What Changes

- Add `Web (Nuxt, bun)` to the `languages` choices in `copier.yml`.
- When selected, `devenv.nix` enables `languages.javascript` with bun.
- Add `parts/gitignore/web.gitignore` and `parts/gitattributes/web.gitattributes`, and include them when selected.
- Add a `web` job to `checks.yml` that runs `bun install --frozen-lockfile`, `lint` and `typecheck` once a `package.json` exists.
- Exclude `node_modules`, `.nuxt` and `.output` from `typos`, `yamllint` and `lychee`.
- Add tests for render, update and removal of the language.
- Leave the app itself to `bun create nuxt@latest`. No `package.json` comes from the template.

## Capabilities

### New Capabilities
- `web-language`: a rendered project that picks Web has bun in its shell, Nuxt ignore rules and a check job that runs when the app exists.

### Modified Capabilities
- None.

## Impact

- `copier.yml`, `template/devenv.nix.jinja`, `template/.github/workflows/checks.yml.jinja`, `template/.gitignore.jinja` and `template/.gitattributes.jinja`.
- New files `parts/gitignore/web.gitignore` and `parts/gitattributes/web.gitattributes`.
- New tests under `tests/`.
- Projects that never pick Web render the same files as today.

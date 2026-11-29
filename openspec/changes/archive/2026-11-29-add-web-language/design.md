## Context

`languages` holds Python today. Python adds an ignore part and an attribute part, and no tools. Typst plans tools and checks as the next step. Web comes first and sets that pattern.
Research on 2026-11-29:
- **Shell.** devenv has `languages.javascript.enable`, `bun.enable` and `bun.install.enable`. Node.js stays on by default, because the Nuxt CLI runs on Node.
- **Create.** The Bun guide uses `bun create nuxt@latest`. This change leaves that command to the owner, per the rule to run generators first.
- **Checks.** The CI gate is `nuxt typecheck`, which runs `vue-tsc`. ESLint through `@nuxt/eslint` needs `nuxt prepare` first, because it reads `.nuxt/eslint.config.mjs`.
- **Lock file.** Bun 1.2 and later writes the text file `bun.lock`.

## Decisions

- **Guarded CI job.** The `web` job runs only when `package.json` exists, and it uses `bun run --if-present` for `lint` and `typecheck`. Fresh projects pass.
- **Tools through `nix shell`.** The job uses `nix shell nixpkgs#bun nixpkgs#nodejs-slim`, like the existing lint job. No new action needs a pinned SHA.
- **No `bun.install.enable`.** That option runs `bun install` on shell entry and prints a notice on stderr when no `package.json` exists. Fresh projects would show that notice on every entry.
- **No ESLint or Prettier files.** `bun create nuxt` and `@nuxt/eslint` own those.

## Risks / Trade-offs

- Any `lint` script that needs `.nuxt` fails until `nuxt prepare` runs. Job steps run `bun nuxt prepare` before lint and typecheck.
- Nuxt output folders are large. Exclusions in `typos`, `yamllint` and `lychee` must cover them.
- Adding a language through an update must stay inside the allowed file set.

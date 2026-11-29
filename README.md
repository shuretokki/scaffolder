# scaffolder

[![standard-readme compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)

Copier template for new projects: checks, CI, and community files.

Render a project with a pinned toolchain, a `justfile` of recipes, GitHub workflows, licence and secret checks, and community files for Linux, macOS and Windows.
You can add Python or Nuxt checks, the management tools (`openspec`, `br` and `okf-rs`) and Renovate.

## Table of Contents

- [Security](#security)
- [Background](#background)
- [Install](#install)
- [Usage](#usage)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)

## Security

Turn on private vulnerability reporting in every rendered repository. Open Settings, then Advanced Security, then Private vulnerability reporting.

This template runs tasks when you render it. Read `_tasks` in `copier.yml` before you pass `--trust`.

## Background

Every new repository needs the same files: CI, linters, a licence check, a secret scan, a code of conduct and a way to update them later.
Copier renders them from one source, and `copier update` brings later changes into a rendered project.

Two routes install the tools:

- **Nix route.** `devenv` provides every tool. On Windows, use WSL2.
- **Non-Nix route.** `mise` and `just` provide the tools on native Windows and on systems without Nix.

## Install

You need `git` and [copier](https://copier.readthedocs.io) 9 or later. This repository is private, so use git credentials that can read it.

To work on the template itself, clone it and open the shell. `devenv shell` provides `copier`:

```sh
git clone https://github.com/shuretokki/scaffolder
cd scaffolder
devenv shell
```

## Usage

Render a project:

```sh
copier copy --trust gh:shuretokki/scaffolder my-project
```

Copier asks eight questions:

| Question           | Meaning                                                                          |
| :----------------- | :------------------------------------------------------------------------------- |
| `project_name`     | Lower case words joined by hyphens.                                              |
| `description`      | One sentence that says what the project does.                                    |
| `conduct_contact`  | Address or link for conduct reports. It must receive mail.                       |
| `platforms`        | `linux`, `macos` and `windows`. Default: `linux`.                                |
| `languages`        | `python` or `nuxt` (bun). Default: none.                                         |
| `management_tools` | Adds `openspec`, `br` and `okf-rs`. Default: on.                                 |
| `renovate`         | Adds Renovate. It needs a GitHub App with `APP_CLIENT_ID` and `APP_PRIVATE_KEY`. |
| `copyright_holder` | Name for the copyright line in `REUSE.toml`.                                     |

Copier renders the latest tag. Add `--vcs-ref=HEAD` to render the current branch.

Then set up the rendered project:

1. Run `git init`, then `just hooks` to install the pre-commit hook.
2. Run `just check` to run every check in parallel.
3. Run `just drift` to compare each installed tool with its pin in `mise.toml`.
4. With management tools on, run `openspec init --tools claude` to regenerate `.claude/`. Git ignores that folder.

`.github/CONTRIBUTING.md` in the rendered project lists the commands and the file to edit for each task.

Update a rendered project later:

```sh
copier update --trust
```

Copier drops answers that no longer exist. This template renamed `tracker_tools` to `management_tools`, so a project rendered before the rename answers the new question once on its next update.

## Limitations

- `br` stores data in SQLite and needs a Linux filesystem. Keep the repository under `~/`, not under `/mnt`.
- On native Windows, only `br --no-db ready` is tested. Write commands are untested.
- Renovate needs a GitHub App that you create by hand.
- Only Python and Nuxt have language checks.

## Contributing

Ask questions in [GitHub issues](https://github.com/shuretokki/scaffolder/issues). Pull requests are accepted.

Work on a branch named `type/short-topic`, write commit messages in Conventional Commits form, and run `just check` before you push.
Plan each change to the template with `openspec` before you build it.

## License

Files carry MIT, Apache-2.0 or CC0-1.0, and the code of conduct text is CC-BY-SA-4.0. `REUSE.toml` lists the licence of every path, and `LICENSES/` holds the texts.

Copyright 2026 Tri Rianto Utomo.

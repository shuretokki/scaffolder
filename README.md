# scaffolder

Copier template for new projects: checks, CI, and community files.

## Table of Contents

- [Security](#security)
- [Background](#background)
- [Install](#install)
- [Usage](#usage)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)

## Security

Turn on private vulnerability reporting in every rendered repository:

1. Open Settings.
2. Select Advanced Security.
3. Turn on Private vulnerability reporting.

This template runs tasks when you render it. Read `_tasks` in `copier.yml` before you pass `--trust`.

## Background

Every new repository needs the same files. These are CI, linters, a licence check, a secret scan and a code of conduct. You also need a way to update them later.
Copier renders the files from one source. Run `copier update` to bring later changes into a rendered project.

You can install the tools in 2 ways:

- Nix route: `devenv` provides every tool. On Windows, use WSL2.
- Non-Nix route: `mise` and `just` provide the tools on native Windows and on systems without Nix.

## Install

You need `git` and [copier](https://copier.readthedocs.io) 9 or later.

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

Copier will asks some questions:

| Question           | Meaning                                                                                       |
| :----------------- | :-------------------------------------------------------------------------------------------- |
| `project_name`     | Lower case words joined by hyphens                                                            |
| `description`      | One sentence that says what the project does                                                  |
| `conduct_contact`  | Address or link for conduct reports. It must receive mail                                     |
| `platforms`        | `linux`, `macos` and `windows`. Default: `linux`                                              |
| `languages`        | `python` or `nuxt` (bun). Default: none                                                       |
| `management_tools` | Adds `openspec`, `bd` and `okf-rs`. Default: on                                               |
| `renovate`         | Adds Renovate. It needs a GitHub App with `APP_CLIENT_ID` and `APP_PRIVATE_KEY`. Default: off |
| `copyright_holder` | Name for the copyright line in `REUSE.toml`                                                   |

Copier renders the latest tag. Add `--vcs-ref=HEAD` to render the current branch.

Then set up the rendered project:

1. Run `git init`, then `just hooks` to install the pre-commit hook.
2. Run `just check` to run every check in parallel.
3. Run `just drift` to compare each installed tool with its pin in `mise.toml`.
4. If you turned on management tools, run `openspec init --tools claude` to regenerate `.claude/`. Git ignores that folder.

`.github/CONTRIBUTING.md` lists the commands and the file to edit for each task.

To update a rendered project later, run:

```sh
copier update --trust
```

## Limitations

These limits apply to the current release. Check them before you depend on the template.

- `bd` stores data in an embedded Dolt database. Keep the repository on the Linux filesystem, such as under `~/`, not under `/mnt`.
- On native Windows, `mise` installs the `bd` pin, and the `bd` commands are untested.
- You must create the GitHub App for Renovate by hand.
- Only Python and Nuxt have language checks.

## Contributing

Ask questions in [GitHub issues](https://github.com/shuretokki/scaffolder/issues). Pull requests are accepted.

To contribute:

1. Work on a branch named `type/short-topic`.
2. Write commit messages in Conventional Commits form.
3. Run `just check` before you push.

Plan each change to the template with `openspec` before you build it.

## License

This project is licensed under the **MIT**, **Apache-2.0**, or **CC0-1.0** license, depending on the file. The Code of Conduct is licensed under **CC-BY-SA-4.0**.

- See [`REUSE.toml`](./REUSE.toml) for the exact license mapping of every file path.
- See the [`LICENSES/`](./LICENSES/) directory for the full text of each license.

Copyright © 2026 Tri Rianto Utomo

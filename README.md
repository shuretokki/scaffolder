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

See the [Scaffolder security policy](.github/SECURITY.md) for supported releases and private vulnerability reporting.

Rendered projects use gitleaks to scan for committed secrets and zizmor to audit GitHub Actions workflows for unsafe patterns.
The workflows pin actions to full commit SHAs, and `pinact` checks those pins.
Enable Renovate to get updates for dependencies and action pins.

GitHub offers private vulnerability reporting for public repositories only.
When your repository becomes public, replace `<owner>` and `<repo>` and run this command.

```sh
gh api -X PUT repos/<owner>/<repo>/private-vulnerability-reporting
```

See [GitHub's guide to configuring private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository).

## Background

Every new repository needs the same files. These are CI, linters, a licence check, a secret scan and a code of conduct. You also need a way to update them later.
Copier renders the files from one source. Run `copier update` to bring later changes into a rendered project.

## Install

You need `git` and [Copier](https://copier.readthedocs.io) 9.5 or later.

To work on the template itself, clone it and let [mise](https://mise.jdx.dev) install the pinned tools, including `just`. This works on Linux, macOS and native Windows.

```sh
git clone https://github.com/shuretokki/scaffolder
cd scaffolder
mise install
```

With Nix, open the default shell instead: `nix develop`. For a smaller shell with Copier and Git, run `nix develop .#copier`. On Windows, use WSL2 for Nix.

## Usage

Render a project:

```sh
copier copy gh:shuretokki/scaffolder my-project
```

Copier asks for the project settings:

| Question             | Meaning                                                                                                                                   |
| :------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| `project_name`       | Lower case words joined by hyphens                                                                                                        |
| `description`        | One sentence that says what the project does                                                                                              |
| `conduct_contact`    | Address or link for conduct reports. It must receive mail                                                                                 |
| `platforms`          | `linux`, `macos` and `windows`. Default: `linux`                                                                                          |
| `languages`          | `typescript` (Bun) or `python`. Default: none                                                                                            |
| `framework`          | `none`, `nuxt` or `sveltekit`. Default: `none`                                                                                            |
| `skip_typescript_sample` | Leaves out the TypeScript starter source file and its sample unit test. Default: off                                                 |
| `management_tools`   | Adds SpecScore, `bd` and the `pm` Just module. Default: on                                                                                |
| `agent_setup`        | Adds the `agents` Just module for dotagents. Default: off                                                                                 |
| `docker_development` | Adds a Nix-built Linux development image for checks in Docker or Podman. Default: off                                                     |
| `renovate`           | Adds Renovate. It needs a GitHub App with `APP_CLIENT_ID` and `APP_PRIVATE_KEY`. Default: off                                             |
| `release`            | Adds Knope with a release pull request and a tag workflow. It needs a GitHub App with `APP_CLIENT_ID` and `APP_PRIVATE_KEY`. Default: off |
| `github_repo`        | GitHub repository as `owner/name` for Knope to open the release pull request. Required when `release` is on. No default                   |
| `copyright_holder`   | Name for the copyright line in `REUSE.toml`                                                                                               |
| `integration_asset_budget` | Adds a [compressed asset budget](docs/spec/features/frontend-asset-checks/README.md) for TypeScript or Nuxt. Default: off |
| `integration_css_report` | Adds [local compiled CSS reports](docs/spec/features/frontend-asset-checks/README.md) for TypeScript or Nuxt. Default: off |
| `integration_design_tokens` | Adds [design token validation and CSS generation](docs/spec/features/design-tokens/README.md) for TypeScript or Nuxt. Default: off |
| `integration_e2e`    | Adds Playwright and a browser smoke test for TypeScript. Default: off                                                                      |
| `integration_effect_backend` | Adds a standalone Effect HTTP API under `backend/` for TypeScript, including SvelteKit. Default: off. |
| `integration_mutation` | Adds Stryker and a mutation testing recipe for TypeScript. Default: off                                                                  |
| `integration_storybook` | Adds a local component catalog for Nuxt 4 or SvelteKit 3 with TypeScript. Default: off                                                 |
| `integration_storybook_pseudo_states` | Adds forced CSS states to an enabled Storybook catalog. Default: off                                                               |
| `integration_strict_styles` | Adds [strict CSS and HTML linting and formatting checks](docs/spec/features/strict-styles/README.md) for TypeScript or Nuxt. Default: off |
| `integration_tailwind_lint` | Checks [Tailwind CSS utilities](docs/spec/features/tailwind-lint/README.md) in TypeScript or Nuxt projects. Default: on for Nuxt, off otherwise |

Copier renders the latest tag. Add `--vcs-ref=HEAD` to render the current branch.

Rendering works on Linux and native Windows with Git and Copier. The project includes its license texts and is ready for `reuse lint` immediately.

Then set up the rendered project:

1. Enter the project directory, run `git init`, and set up the tools for your platform as described in `.github/CONTRIBUTING.md`. On native Windows, use `mise exec -- just` for the Just commands below.
2. If you enabled management tools, run `just pm init` to initialize Beads and check the SpecScore setup under `docs/`. Run `just pm skills --harness claude` to sync SpecScore skills into the checkout.
3. If you enabled agent setup, make sure `dotagents` is available and run `just agents init` to create `agents.toml`.
4. Run `just hooks` to install the pre-commit hook, then run `just check` to check the project.

Your project's `.github/CONTRIBUTING.md` lists commands and files for common tasks.
If you're choosing tools for a web interface, see [Optional frontend tooling](docs/frontend-tooling.md).

### Start with a framework

Generate your app first because framework generators reject or overwrite files in a folder that already contains this template.

1. Create your app with its official generator. Run `bunx sv create my-app` for SvelteKit or `bunx nuxi init my-app` for Nuxt.
2. In `my-app`, run `git init` if needed and commit your generated app.
3. From its parent folder, run `copier copy gh:shuretokki/scaffolder my-app` and select your framework.
4. Copier asks about `.gitignore`, `package.json`, and `tsconfig.json`. Accept its version of each, then use `git diff` to find and restore your app's scripts and dependencies in `package.json`.
5. Follow your framework's setup steps in your generated project's `.github/CONTRIBUTING.md`, then run `just format` and `just check`.

### Update a project

Start with a clean Git checkout of the rendered project:

```sh
copier update --answers-file .config/.copier.yml
```

Copier reads your answers file name from your update command. Rendered projects pass this flag through `just update`. Projects rendered before 0.1.15 keep answers in `.copier-answers.yml`. Run your first update without this flag. Copier reads that file and writes `.config/.copier.yml` in its place. Use this flag for later updates.

If your project uses Nix, run `nix flake update nixpkgs` after an update that adds just-lsp. `just lint` needs just-lsp 0.12.0 or newer, and older locks hold a release that rejects valid recipes.

If your saved template revision still declares setup tasks, review that revision
first. Copier requires `--trust` for that one update even when `--skip-tasks`
prevents task execution. Pass both flags together when updating to the task-free
release. Review the diff before committing the update.

When moving from a release before 0.1.14 to 0.1.14 or later, review this option migration and pass `--trust`. Copier keeps browser and mutation testing enabled for existing TypeScript projects unless you supply different answers.

If you rendered your project before the template removed devenv, run `nix develop` after updating to enter the new tool shell.
If you use direnv, allow the updated `.envrc`, which runs `use flake`.
Delete `.devenv/` by hand. The `just clean` recipe clears `.direnv/` and any configured build caches.

If SpecScore reports `Access is denied` while syncing a directory on native Windows, run the scaffolding command from a checkout on the WSL Linux filesystem. The starter files supplied by Copier support validation on native Windows.

#### Update from OpenSpec

After `copier update`, activate the updated toolchain.
Copier adds the SpecScore starter files and preserves your existing `openspec/` files.
Convert living requirements into SpecScore Features under `docs/spec/features/` and pending work into Ideas under `docs/spec/ideas/`.
Use `specscore feature new --project docs` and `specscore idea new <slug> --project docs` to create the new documents.

Run `just pm validate` to check the converted specs.
Once validation passes, commit or back up the originals before removing `openspec/` and its old generated skills and commands.
Run `just pm skills --harness claude` to install the new Claude skills in the checkout.

## Limitations

These limits apply to this release. Check them before you depend on Scaffolder.

- Storybook 11 cannot infer Svelte props with TypeScript 7. Use explicit story args and metadata.
- `bd` stores data in an embedded Dolt database. Keep the repository on the Linux filesystem, such as under `~/`, not under `/mnt`.
- On native Windows, `mise` installs the `bd` pin, and the `bd` commands are untested.
- You must create the GitHub App for Renovate by hand.

## Contributing

Ask questions in [GitHub issues](https://github.com/shuretokki/scaffolder/issues). Pull requests are accepted.

To contribute:

1. Work on a branch named `type/short-topic`.
2. Write commit messages in Conventional Commits form.
3. Run `just check` before you push.

Run `just hooks` to install the pre-commit checks for spelling, workflows, YAML, Markdown, secrets, and license metadata.

Write a change spec under `docs/spec/` before work that alters tools, recipes or checks. Use `docs/` as the SpecScore project root and validate the spec with `just pm validate`.
See [the contributor guide](.github/CONTRIBUTING.md) to add a template module.

Run `just pm close <id>` to close a Beads issue and verify its state.
Pass multiple IDs to close them together. With `github.repository` set in
Beads, the recipe syncs those IDs to GitHub. It uses `gh` to verify linked issues.

Run the full template suite on native Windows:

```sh
mise exec -- uv run --project tests pytest tests
```

With Nix, run `nix develop .#tests -c uv run --project tests pytest tests`.

Add Nix packages to `nix/packages.nix`. Both the flake shell and the dev image
use that list. Add the corresponding native tool pin to `.config/mise.toml` when needed.

### Run Scaffolder checks in a Linux container

This route runs `just check` on the Scaffolder checkout. Run these commands from
its root in a POSIX shell with a container engine in Linux container mode.

Choose your engine for the commands below:

```sh
engine=docker
```

Set `engine=podman` for rootless Podman.

#### Build with host Nix (maintainers)

On an x86-64 Linux host with Nix and flakes enabled, build the archive and load
it into your engine:

```sh
archive=$(nix build --no-link --no-update-lock-file --print-out-paths "path:$PWD#image") &&
  "$engine" load --input "$archive"
```

#### Build without host Nix (contributors)

On Linux or WSL, the recipe runs the official Nix builder image and loads the
result into your engine. It needs network access and several GiB of container storage. It mounts
copies of `flake.nix`, `flake.lock`, and `nix/` and uses a disposable Nix store.
Use a checkout you trust because the builder runs with Nix sandboxing disabled.

```sh
CONTAINER_ENGINE="$engine" just image
```

#### Run the checks

Both builds use the package revisions in `flake.lock` and load
`scaffolder:dev`. Run its default `just check` command with the checkout
mounted read-only and networking disabled. The image defaults to uid and gid 1000.

```sh
"$engine" run --rm --pull=never --network=none \
  --mount "type=bind,source=$PWD,target=/workspace,readonly" \
  scaffolder:dev
```

If your checkout permissions require your host identity, use `--userns=keep-id`
with rootless Podman or `--user "$(id -u):$(id -g)"` with Docker on Linux.

## License

This project is licensed under the **MIT**, **Apache-2.0**, or **CC0-1.0** license, depending on the file. The root [`LICENSE`](./LICENSE) file holds the Apache-2.0 text that covers the project's own code and documentation. The Code of Conduct is licensed under **CC-BY-SA-4.0**.

- See [`REUSE.toml`](./REUSE.toml) for the exact license mapping of every file path.
- See the [`LICENSES/`](./LICENSES/) directory for the full text of each license.

Copyright © 2026 Tri Rianto Utomo

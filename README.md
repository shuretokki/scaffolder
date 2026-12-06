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
| `management_tools` | Adds `openspec` and `bd`. Default: on                                                         |
| `renovate`         | Adds Renovate. It needs a GitHub App with `APP_CLIENT_ID` and `APP_PRIVATE_KEY`. Default: off |
| `copyright_holder` | Name for the copyright line in `REUSE.toml`                                                   |

Copier renders the latest tag. Add `--vcs-ref=HEAD` to render the current branch.

Then set up the rendered project:

1. Run `git init`, then `just hooks` to install the pre-commit hook.
2. Run `just check` to run every check in parallel.
3. Run `just drift` to compare each installed tool with its pin in `mise.toml`.
4. If you turned on management tools, run `openspec init --tools claude` to regenerate `.claude/`. Git ignores that folder.

`.github/CONTRIBUTING.md` lists the commands and the file to edit for each task.

### Render without host Nix

On Linux, use rootless Podman to run Copier and its setup tasks in a disposable
Nix container. Start from a clean local Scaffolder clone at the revision you
want to render. Run these commands from that clone in a POSIX shell:

```sh
source_dir=$(pwd -P)
output_dir=$(mktemp -d "$HOME/scaffolder-output.XXXXXX")
podman run --rm -it --userns=host \
  --env 'NIX_CONFIG=sandbox = false' \
  --env DEVENV_TUI=false \
  --mount "type=bind,source=$source_dir,target=$source_dir,readonly" \
  --mount "type=bind,source=$output_dir,target=/output" \
  --workdir /output docker.io/nixos/nix:2.28.5 \
  nix --extra-experimental-features 'nix-command flakes' develop \
    --accept-flake-config --no-write-lock-file "path:$source_dir#copier-setup" \
    --command copier copy --trust --vcs-ref=HEAD "$source_dir" my-project
```

Copier writes the project to `"$output_dir/my-project"`. Choose the Docker
development option if you also want the generated Linux check image. Copier
records your local clone's absolute path. Keep the clone at that path and mount
it there again for future container runs that use that source.

Setup needs network access and several GiB of free container storage. It uses
the container's own Nix store without mounting host credentials or an engine
socket. Use a clone without local secrets. `--trust` runs the template tasks,
and `--accept-flake-config` accepts the clone's Nix cache configuration. Review
both before running this command because Nix sandboxing is disabled in the
container. Docker Engine is not verified for this setup command.

To exercise default setup, optional setup, and a task-enabled update from this
checkout, run the opt-in integration test:

```sh
TEST_CONTAINER_SETUP=1 uv run --project tests pytest tests/test_container_setup.py -n 0
```

### Update a project

With Copier and devenv on the host, run this from the rendered project:

```sh
copier update --trust
```

#### Update without host Nix

For a project rendered with the Podman command above, keep the Scaffolder
clone at the absolute path saved as `_src_path` in `.copier-answers.yml`.
Fetch the release tags in that clone and review the version and tasks before
updating. Start in the rendered project's clean Git checkout with its `.git`
directory in the project root.

```sh
source_dir=/absolute/path/to/scaffolder
project_dir=$(pwd -P)
podman run --rm -it --userns=host \
  --env 'NIX_CONFIG=sandbox = false' \
  --env DEVENV_TUI=false \
  --env GIT_AUTHOR_NAME=Copier --env GIT_AUTHOR_EMAIL=copier@example.invalid \
  --env GIT_COMMITTER_NAME=Copier --env GIT_COMMITTER_EMAIL=copier@example.invalid \
  --mount "type=bind,source=$source_dir,target=$source_dir,readonly" \
  --mount "type=bind,source=$project_dir,target=/project" \
  --workdir /project docker.io/nixos/nix:2.28.5 \
  nix --extra-experimental-features 'nix-command flakes' develop \
    --accept-flake-config --no-write-lock-file "path:$source_dir#copier-setup" \
    --command copier update --trust
```

This uses the same isolated builder and trust settings as the initial render.
Use the supplied Git identity for temporary commits. Copier selects the latest
release tag and runs the update tasks inside the container. Review the changes
and resolve any conflicts on the host.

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

Run `just management close <id>` to close a Beads issue and verify its state.
Pass multiple IDs to close them together. With `github.repository` set in
Beads, the recipe syncs those IDs to GitHub. It uses `gh` to verify linked issues.

Run `uv run --project tests pytest tests` in the devenv shell for the full
template suite. On native Windows, run the render and recipe tests that can
skip Copier's setup tasks:

```sh
mise exec -- uv run --project tests pytest tests/test_docker_development.py tests/test_management_off.py tests/test_just_recipes.py
```

Add Nix packages to `nix/packages.nix`. Both devenv and the contributor image
use that list. Add the corresponding native tool pin to `mise.toml` when needed.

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
`scaffolder:contributor`. Run its default `just check` command with the checkout
mounted read-only and networking disabled. The image defaults to uid and gid 1000.

```sh
"$engine" run --rm --pull=never --network=none \
  --mount "type=bind,source=$PWD,target=/workspace,readonly" \
  scaffolder:contributor
```

If your checkout permissions require your host identity, use `--userns=keep-id`
with rootless Podman or `--user "$(id -u):$(id -g)"` with Docker on Linux.

## License

This project is licensed under the **MIT**, **Apache-2.0**, or **CC0-1.0** license, depending on the file. The Code of Conduct is licensed under **CC-BY-SA-4.0**.

- See [`REUSE.toml`](./REUSE.toml) for the exact license mapping of every file path.
- See the [`LICENSES/`](./LICENSES/) directory for the full text of each license.

Copyright © 2026 Tri Rianto Utomo

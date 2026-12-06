# Shared recipes for this repository.
set minimum-version := "1.56.0"
set default-list
set lazy
set export
set ignore-comments

[unix]
set shell := ["bash", "-euo", "pipefail", "-c"]

[windows]
set shell := ["pwsh.exe", "-NoLogo", "-NoProfile", "-Command"]

[group("management")]
mod management '.config/just/management.just'

root := justfile_directory()
system := os() + "/" + arch()
in_ci := env("CI", "false")

alias c := check
alias l := lint

# Run every check in parallel.
[group("checks")]
[parallel]
check: lint actions links

# Run text and YAML linters.
[group("checks")]
[parallel]
lint: typos yamllint

[group("checks")]
typos *args:
    {{ require("typos") }} {{ args }}

# Lint every YAML file in strict mode.
[group("checks")]
yamllint *paths=".":
    {{ require("yamllint") }} --strict {{ paths }}

# Check workflows with actionlint, zizmor and pinact.
[group("checks")]
[parallel]
actions: actionlint zizmor pinact

[group("checks")]
actionlint:
    {{ require("actionlint") }}

# Audit workflows for insecure patterns.
[group("checks")]
zizmor:
    {{ require("zizmor") }} .github/workflows

# Verify that every action is pinned to a commit SHA.
[group("checks")]
pinact:
    {{ require("pinact") }} run --check

# Check links, offline by default.
[group("checks")]
links mode="--offline" *args:
    {{ require("lychee") }} {{ mode }} --no-progress {{ args }} .

# Check licence headers.
[group("checks")]
[unix]
reuse:
    reuse lint

# Pin every action to a commit SHA. This rewrites workflow files.
[confirm("Rewrite the workflows to pin every action?")]
[group("fixes")]
pin:
    {{ require("pinact") }} run

# Delete devenv and direnv caches.
[confirm("Delete .devenv and .direnv?")]
[group("fixes")]
[unix]
clean:
    rm -rf .devenv .direnv

# Any hook that it did not write stays untouched.
# Install a pre-commit hook that runs the fast checks. Devenv installs its own hook.
[group("fixes")]
[unix]
hooks:
    hook="$(git rev-parse --git-path hooks/pre-commit)"; if [ -e "$hook" ] && ! grep -q "written by just hooks" "$hook"; then echo "$hook exists and was not written by just hooks."; exit 1; fi; printf '#!/bin/sh\n# written by just hooks\nexec just lint actionlint\n' > "$hook"; chmod +x "$hook"

# Any hook that it did not write stays untouched.
# Install a pre-commit hook that runs the fast checks.
[group("fixes")]
[windows]
hooks:
    $hook = git rev-parse --git-path hooks/pre-commit; if ((Test-Path $hook) -and -not (Select-String -Quiet 'written by just hooks' $hook)) { Write-Error "$hook exists and was not written by just hooks."; exit 1 }; Set-Content -NoNewline -Encoding ascii $hook "#!/bin/sh`n# written by just hooks`nexec just lint actionlint`n"

# Print platform, project root and tool versions.
[group("info")]
[no-cd]
doctor:
    @echo "system: {{ system }}"
    @echo "root:   {{ root }}"
    @echo "ci:     {{ in_ci }}"
    {{ require("typos") }} --version
    {{ require("yamllint") }} --version
    {{ require("actionlint") }} --version
    {{ require("zizmor") }} --version
    {{ require("pinact") }} --version
    {{ require("lychee") }} --version

# Patch mismatches only warn, because nixpkgs trails each release by days.
# Compare each installed tool with its pin in mise.toml.
[group("info")]
[script("bash")]
[unix]
drift:
    set -euo pipefail
    declare -A command_of=([beads]=bd)
    pattern='^"([^"]+)" = "([^"]+)"'
    failed=0
    while IFS= read -r line; do
        [[ $line =~ $pattern ]] || continue
        key="${BASH_REMATCH[1]}"
        pin="${BASH_REMATCH[2]}"
        name="${key##*[/:]}"
        bin="${command_of[$name]:-$name}"
        if ! command -v "$bin" > /dev/null; then
            echo "missing: $bin (pin $pin)"
            failed=1
            continue
        fi
        have="$("$bin" --version 2>&1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)"
        if [[ "${have%.*}" != "${pin%.*}" ]]; then
            echo "drift: $bin is $have, mise.toml pins $pin"
            failed=1
        elif [[ "$have" != "$pin" ]]; then
            echo "warn: $bin is $have, mise.toml pins $pin"
        fi
    done < mise.toml
    exit "$failed"

# Build and load the contributor image on Linux or WSL.
[group("development")]
[positional-arguments]
[script("sh")]
[unix]
image *args:
    set -eu

    fail() { printf '%s\n' "$*" >&2; exit 1; }

    if [ "$#" -ne 0 ]; then
        printf '%s\n' 'Usage: CONTAINER_ENGINE=podman|docker just image' >&2
        case $1 in -h|--help) exit 0 ;; *) exit 2 ;; esac
    fi

    if [ "$(uname -s)" != Linux ]; then
        fail 'Run this recipe on Linux or in WSL.'
    fi
    engine=${CONTAINER_ENGINE:-}
    if [ -z "$engine" ]; then
        if command -v podman >/dev/null 2>&1; then engine=podman; else engine=docker; fi
    fi
    case $engine in podman|docker) ;; *) fail 'CONTAINER_ENGINE must be podman or docker.' ;; esac
    command -v "$engine" >/dev/null 2>&1 || fail "Install or enable $engine to build the image."

    root=$(pwd -P)
    [ ! -L "$root/nix" ] || fail 'Refusing a symlinked nix/ build context.'
    [ -d "$root/nix" ] || fail 'Expected a nix/ build context.'
    [ -z "$(find "$root/nix" ! -type d ! -type f -print -quit)" ] || fail 'Expected regular files in nix/.'
    scratch=$(mktemp -d "${TMPDIR:-/tmp}/image.XXXXXXXX")
    trap 'rm -rf -- "$scratch"' EXIT
    trap 'exit 1' HUP INT TERM
    context=$scratch/context
    mkdir "$context"

    for file in flake.nix flake.lock; do
        [ -f "$root/$file" ] && [ ! -L "$root/$file" ] || fail "Expected a regular build input: $file"
        cp "$root/$file" "$context/"
    done
    cp -R "$root/nix" "$context/"

    "$engine" run --rm --pull=missing --security-opt=no-new-privileges \
        --volume "$context:/build-context:ro,Z" \
        docker.io/nixos/nix:2.28.5 sh -eu -c '
            archive=$(nix --extra-experimental-features "nix-command flakes" \
                --option sandbox false \
                --option extra-substituters https://devenv.cachix.org \
                --option extra-trusted-public-keys devenv.cachix.org-1:w1cLUi8dv3hnoSPGAuibQv+f9TZLr6cv/Hm9XgU50cw= \
                build --no-link --no-update-lock-file --print-out-paths path:/build-context#image)
            exec cat "$archive"
        ' > "$scratch/image.tar.gz"
    "$engine" load -i "$scratch/image.tar.gz"

[group("info")]
fmt-check:
    just --unstable --fmt --check

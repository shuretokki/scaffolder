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

[group("pm")]
mod pm 'template/.config/{% if management_tools %}just{% endif %}/pm.just'

root := justfile_directory()
system := os() + "/" + arch()
in_ci := env("CI", "false")

alias c := check
alias l := lint

# Run every check in parallel.
[group("checks")]
[parallel]
check: lint actions links pm::validate rumdl

# Run text, YAML and recipe linters.
[group("checks")]
[parallel]
lint: typos yamllint just-lsp just-shellcheck nix-lint

# Check spelling with the repository dictionary.
[group("checks")]
typos *args:
    {{ require("typos") }} --config .config/text/typos.toml {{ args }}

# Lint every YAML file in strict mode.
[group("checks")]
yamllint *paths=".":
    {{ require("yamllint") }} --strict --config-file .config/text/yamllint.yaml {{ paths }}

# Analyze recipes for errors with just-lsp.
[group("checks")]
just-lsp:
    {{ require("just-lsp") }} analyze

# Check shell code in recipes with just-shellcheck.
[group("checks")]
just-shellcheck:
    {{ require("just-shellcheck") }}

# Check Nix formatting, style and unused code.
[group("checks")]
[unix]
nix-lint:
    find flake.nix nix -name "*.nix" -exec {{ require("nixfmt") }} --check {} +
    {{ require("statix") }} check .
    {{ require("deadnix") }} --fail flake.nix nix

# Explain where Nix checks run.
[group("checks")]
[windows]
nix-lint:
    @echo "Nix checks run in CI, WSL and Nix shells."

# Lint Markdown with the repository configuration.
[group("checks")]
rumdl:
    {{ require("rumdl") }} check --config .config/rumdl.toml .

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

# Regenerate Gitignore parts from the pinned revision or verify them with check.
[arg("mode", pattern="generate|check")]
[group("development")]
[script("uv", "run", "--no-project", "--script")]
gitignore mode="generate":
    import os
    import subprocess
    import sys
    from pathlib import Path
    from tempfile import TemporaryDirectory

    revision = "34e7fdd2349595fbbdfa2fb4958a1bd2fb0d9303"
    upstream = "https://github.com/github/gitignore.git"
    parts = {
        "platforms/linux/gitignore": ("Linux", "GitHub Global: Linux", ()),
        "platforms/macos/gitignore": ("macOS", "GitHub Global: macOS", ()),
        "platforms/windows/gitignore": ("Windows", "GitHub Global: Windows", ()),
        "languages/python/gitignore": ("Python", "GitHub: Python", ()),
        "languages/nuxt/gitignore": ("Node", "Web: Nuxt, bun, node ", (
            ".nuxt/", ".output/", ".data/", "dist/", "logs/", ".fleet/", ".idea/",
        )),
        "gitignore/typescript.gitignore": ("Node", "Web: TypeScript, node", (
            "coverage/", "playwright-report/", "test-results/", ".stryker-tmp/",
        )),
    }

    with TemporaryDirectory() as scratch:
        env = os.environ.copy()
        cache = Path(scratch)
        if sys.platform == "darwin":
            env["HOME"] = scratch
            cache = cache / "Library" / "Caches"
        else:
            env.update(LOCALAPPDATA=scratch, XDG_CACHE_HOME=scratch)
        checkout = cache / "gibo" / "gitignore-boilerplates"
        subprocess.run(["git", "init", "--quiet", str(checkout)], check=True)
        subprocess.run(
            ["git", "fetch", "--quiet", "--depth=1", "--no-tags", upstream, revision],
            cwd=checkout, check=True,
        )
        subprocess.run(
            ["git", "checkout", "--quiet", "--detach", revision], cwd=checkout, check=True,
        )
        boilerplates = {
            name: subprocess.check_output(["gibo", "dump", name], env=env)
            for name in dict.fromkeys(name for name, _, _ in parts.values())
        }

    output = {}
    for part, (name, title, local) in parts.items():
        border = "###" + "-" * (len(title) + 4) + "###"
        banner = f"{border}\n###  {title}  ###\n{border}\n\n"
        content = banner.encode() + boilerplates[name].replace(b"\r\n", b"\n")
        if local:
            content += ("\n# Project-specific patterns\n" + "\n".join(local) + "\n").encode()
        output[Path("parts") / part] = content

    if "{{ mode }}" == "check":
        stale = [
            str(path) for path, content in output.items()
            if not path.is_file() or path.read_bytes() != content
        ]
        if stale:
            raise SystemExit("Run just gitignore to regenerate: " + ", ".join(stale))
    else:
        for path, content in output.items():
            path.write_bytes(content)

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

# Delete the direnv cache.
[confirm("Delete .direnv?")]
[group("fixes")]
[unix]
clean:
    rm -rf .direnv

# Install a pre-commit hook that runs the fast checks.
[group("fixes")]
[unix]
[script("bash", "-euo", "pipefail")]
hooks:
    hook="$(git rev-parse --git-path hooks/pre-commit)"
    if [ -L "$hook" ] || { [ -e "$hook" ] && { [ ! -f "$hook" ] || ! grep -Fq "written by just hooks" "$hook"; }; }; then
        echo "$hook exists and was not written by just hooks." >&2
        exit 1
    fi
    mkdir -p -- "$(dirname -- "$hook")"
    printf '%s\n' '#!/bin/sh' '# written by just hooks' \
        'if command -v mise >/dev/null 2>&1; then' \
        '    exec mise exec -- prek run --config .config/prek.yaml --stage pre-commit' \
        'fi' \
        'exec prek run --config .config/prek.yaml --stage pre-commit' > "$hook"
    chmod +x "$hook"

# Install a pre-commit hook that runs the fast checks.
[group("fixes")]
[windows]
hooks:
    $ErrorActionPreference = 'Stop'; \
    $hook = git rev-parse --git-path hooks/pre-commit; \
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; \
    $existing = Get-Item -LiteralPath $hook -Force -ErrorAction SilentlyContinue; \
    if ($existing -and ($existing.LinkType -or $existing.PSIsContainer -or \
        -not (Select-String -Quiet -SimpleMatch -CaseSensitive -Pattern 'written by just hooks' -LiteralPath $hook))) { \
        Write-Error "$hook exists and was not written by just hooks."; \
    }; \
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $hook) | Out-Null; \
    $shim = @( \
        '#!/bin/sh', \
        '# written by just hooks', \
        'if command -v mise >/dev/null 2>&1; then', \
        '    exec mise exec -- prek run --config .config/prek.yaml --stage pre-commit', \
        'fi', \
        'exec prek run --config .config/prek.yaml --stage pre-commit' \
    ); \
    Set-Content -LiteralPath $hook -NoNewline -Encoding ascii -Value (($shim -join "`n") + "`n")

# Print platform, project root and tool versions.
[group("info")]
[no-cd]
doctor:
    @echo "system: {{ system }}"
    @echo "root:   {{ root }}"
    @echo "ci:     {{ in_ci }}"
    {{ require("typos") }} --version
    {{ require("yamllint") }} --version
    {{ require("just-lsp") }} --version
    {{ require("just-shellcheck") }} --version
    {{ require("shellcheck") }} --version
    {{ require("actionlint") }} --version
    {{ require("zizmor") }} --version
    {{ require("pinact") }} --version
    {{ require("lychee") }} --version

# Compare each installed tool with its pin in mise.toml.
[group("info")]
[script("bash")]
[unix]
drift:
    set -euo pipefail
    declare -A command_of=([beads]=bd)
    declare -A version_arg=([gibo]=version)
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
        have="$("$bin" "${version_arg[$bin]:---version}" 2>&1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)"
        if [[ "${have%.*}" != "${pin%.*}" ]]; then
            echo "drift: $bin is $have, .config/mise.toml pins $pin"
            failed=1
        elif [[ "$have" != "$pin" ]]; then
            echo "warn: $bin is $have, .config/mise.toml pins $pin"
        fi
    done < .config/mise.toml
    exit "$failed"

# Build and load the dev image on Linux or WSL.
[group("development")]
[positional-arguments]
[script("sh")]
[unix]
image *args:
    # shellcheck disable=SC2015,SC2016 # -- fail exits, and nix expands these variables
    # just-shellcheck: allow(manual-required-check, manual-os-detection) -- one script serves each platform
    set -eu

    fail() { printf '%s\n' "$*" >&2; exit 1; }

    usage='Usage: CONTAINER_ENGINE=podman|docker just image [package] [context...]'
    package=${1-image}
    case $package in
        -h|--help) printf '%s\n' "$usage"; exit 0 ;;
        ''|-*) printf '%s\n' "$usage" >&2; exit 2 ;;
    esac
    [ "$#" -eq 0 ] || shift

    if [ "$(uname -s)" != Linux ]; then
        fail 'Run this recipe on Linux or in WSL.'
    fi
    root=$(pwd -P)
    scratch=$(mktemp -d "${TMPDIR:-/tmp}/image.XXXXXXXX")
    trap 'rm -rf -- "$scratch"' EXIT
    trap 'exit 1' HUP INT TERM
    context=$scratch/context
    mkdir "$context"

    for file in flake.nix flake.lock; do
        [ -f "$root/$file" ] && [ ! -L "$root/$file" ] || fail "Expected a regular build input: $file"
        cp "$root/$file" "$context/"
    done
    for path in nix "$@"; do
        directory=${path#./}
        directory=${directory%/}
        case /$directory/ in
            *//*|*/./*|*/../*) fail "Expected a project-relative build context directory: $path" ;;
        esac
        ancestor=$directory
        while :; do
            [ ! -L "$root/$ancestor" ] || fail "Refusing a symlinked $ancestor/ build context."
            case $ancestor in */*) ancestor=${ancestor%/*} ;; *) break ;; esac
        done
        [ -d "$root/$directory" ] || fail "Missing $directory/ directory. Create it before running just image."
        irregular=$(find "$root/$directory" ! -type d ! -type f -print -quit) || fail "Cannot inspect $directory/."
        [ -z "$irregular" ] || fail "Expected regular files in $directory/."
        mkdir -p "$context/$directory"
        cp -R "$root/$directory/." "$context/$directory/"
    done

    engine=${CONTAINER_ENGINE:-}
    if [ -z "$engine" ]; then
        if command -v podman >/dev/null 2>&1; then engine=podman; else engine=docker; fi
    fi
    case $engine in podman|docker) ;; *) fail 'CONTAINER_ENGINE must be podman or docker.' ;; esac
    command -v "$engine" >/dev/null 2>&1 || fail "Install or enable $engine to build the image."

    "$engine" run --rm --pull=missing --security-opt=no-new-privileges \
        --volume "$context:/build-context:ro,Z" \
        docker.io/nixos/nix:2.28.5 sh -eu -c '
            archive=$(nix --extra-experimental-features "nix-command flakes" \
                --option sandbox false \
                build --no-link --no-update-lock-file --print-out-paths "path:/build-context#$1")
            exec cat "$archive"
        ' sh "$package" > "$scratch/image.tar.gz"
    "$engine" load -i "$scratch/image.tar.gz"

# Build and load the dev image through WSL.
[group("development")]
[positional-arguments]
[script("uv", "run", "--no-project", "--script")]
[windows]
image *args:
    import os
    import shutil
    import subprocess
    import sys

    wsl = shutil.which("wsl.exe")
    if wsl is None:
        raise SystemExit("Install or enable WSL (wsl.exe) to build the image.")

    distro = os.environ.get("IMAGE_WSL_DISTRO")
    distribution = ["--distribution", distro] if distro else []
    engine = os.environ.get("CONTAINER_ENGINE")
    engine_env = [] if engine is None else [f"CONTAINER_ENGINE={engine}"]
    dispatch = """
        root=$(wslpath -u "$1")
        shift
        cd "$root"
        if ! command -v just >/dev/null 2>&1; then
            printf '%s\\n' 'Install just in WSL to build the image.' >&2
            exit 1
        fi
        exec env "$@"
    """
    result = subprocess.run([
        wsl, *distribution, "--exec", "sh", "-eu", "-c", dispatch,
        "sh", os.getcwd(), *engine_env, "just", "image", *sys.argv[1:],
    ])
    raise SystemExit(result.returncode)

[group("info")]
fmt-check:
    just --unstable --fmt --check

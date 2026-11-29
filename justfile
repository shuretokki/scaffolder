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

[group("tracker")]
mod tracker

# Constants and tools
root := justfile_directory()
system := os() + "/" + arch()
in_ci := env("CI", "false")

alias c := check
alias l := lint

# Run every check in parallel.
[group("checks")]
[parallel]
check: lint actions links

# Run the text and YAML linters.
[group("checks")]
[parallel]
lint: typos yamllint

# Find typos in all text files.
[group("checks")]
typos *args:
    {{ require("typos") }} {{ args }}

# Lint every YAML file in strict mode.
[group("checks")]
yamllint *paths=".":
    {{ require("yamllint") }} --strict {{ paths }}

# Check the workflows with actionlint, zizmor and pinact.
[group("checks")]
[parallel]
actions: actionlint zizmor pinact

# Lint the workflow syntax.
[group("checks")]
actionlint:
    {{ require("actionlint") }}

# Audit the workflows for insecure patterns.
[group("checks")]
zizmor:
    {{ require("zizmor") }} .github/workflows

# Verify that every action is pinned to a commit SHA.
[group("checks")]
pinact:
    {{ require("pinact") }} run --check

# Check links. The default mode needs no network.
[group("checks")]
links mode="--offline" *args:
    {{ require("lychee") }} {{ mode }} --no-progress {{ args }} .

# Check licence headers. The `reuse` tool has no Windows build. CI runs it there.
[group("checks")]
[unix]
reuse:
    reuse lint

# Pin every action to a commit SHA. This edits the workflows.
[confirm("Rewrite the workflows to pin every action?")]
[group("fixes")]
pin:
    {{ require("pinact") }} run

# Delete caches that devenv and direnv create.
[confirm("Delete .devenv and .direnv?")]
[group("fixes")]
[unix]
clean:
    rm -rf .devenv .direnv

# Delete caches that devenv and direnv create.
[confirm("Delete .devenv and .direnv?")]
[group("fixes")]
[windows]
clean:
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue .devenv, .direnv

# Install a pre-commit hook that runs the fast checks. Devenv installs its own hook.
# The recipe keeps any hook that it did not write.
[group("fixes")]
[unix]
hooks:
    hook="$(git rev-parse --git-path hooks/pre-commit)"; if [ -e "$hook" ] && ! grep -q "written by just hooks" "$hook"; then echo "$hook exists and was not written by just hooks."; exit 1; fi; printf '#!/bin/sh\n# written by just hooks\nexec just lint actionlint\n' > "$hook"; chmod +x "$hook"

# Install a pre-commit hook that runs the fast checks.
# The recipe keeps any hook that it did not write.
[group("fixes")]
[windows]
hooks:
    $hook = git rev-parse --git-path hooks/pre-commit; if ((Test-Path $hook) -and -not (Select-String -Quiet 'written by just hooks' $hook)) { Write-Error "$hook exists and was not written by just hooks."; exit 1 }; Set-Content -NoNewline -Encoding ascii $hook "#!/bin/sh`n# written by just hooks`nexec just lint actionlint`n"

# ----------------------------------------------------------------------------
# Information
# ----------------------------------------------------------------------------

# Print the platform, the project root and the version of each tool.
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

# Compare each installed tool with its pin in mise.toml. Minor mismatches fail.
# Patch mismatches only warn, because nixpkgs trails each release by days.
[group("info")]
[script("bash")]
[unix]
drift:
    set -euo pipefail
    declare -A command_of=([beads_rust]=br)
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

# Check that this justfile is formatted.
[group("info")]
fmt-check:
    just --unstable --fmt --check

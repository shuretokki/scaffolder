# Create tracker folders in a fresh project.
[group("tracker")]
init:
    br init
    openspec init --tools none
    okf-rs init --no-agent-files

# List issues that are ready to start.
[group("tracker")]
[unix]
ready:
    br ready

# On Windows, br 0.7.6 overflows its stack while it creates its database.
# List issues that are ready to start, from JSONL only.
[group("tracker")]
[windows]
ready:
    br --no-db ready

# Export issues to the JSONL file.
[group("tracker")]
sync:
    br sync --flush-only

# Validate one change in strict mode.
[arg("name", pattern="[a-z0-9-]+", help="Change name in kebab case")]
[group("tracker")]
validate name:
    openspec validate {{ name }} --strict

# List open changes.
[group("tracker")]
changes:
    openspec list

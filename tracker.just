# Create the tracker folders in a fresh project.
[group("tracker")]
init:
    br init
    openspec init --tools none
    okf-rs init --no-agent-files

# List the issues that are ready to start.
[group("tracker")]
[unix]
ready:
    br ready

# On Windows, br 0.7.6 overflows its stack while it creates the database.
# This recipe reads the JSONL file only.
[group("tracker")]
[windows]
ready:
    br --no-db ready

# Write the issue database to the JSONL file.
[group("tracker")]
sync:
    br sync --flush-only

# Validate one change in strict mode.
[arg("name", pattern="[a-z0-9-]+", help="Change name in kebab case")]
[group("tracker")]
validate name:
    openspec validate {{ name }} --strict

# List the changes that are still open.
[group("tracker")]
changes:
    openspec list

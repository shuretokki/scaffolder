# Create management folders in a fresh project.
[group("management")]
init:
    br init
    openspec init --tools none
    okf-rs init --no-agent-files

# List issues that are ready to start.
[group("management")]
[unix]
ready:
    br ready

# On Windows, br 0.7.6 overflows its stack while it creates its database.
# List issues that are ready to start, from JSONL only.
[group("management")]
[windows]
ready:
    br --no-db ready

# Write the OpenSpec skills and commands for your agent tools. Git ignores the output.
[arg("tools", help="Comma-separated OpenSpec tool ids, or all")]
[group("management")]
skills tools="agents,claude":
    openspec init --tools {{ tools }}

# Export issues to the JSONL file.
[group("management")]
sync:
    br sync --flush-only

# Validate one change in strict mode.
[arg("name", pattern="[a-z0-9-]+", help="Change name in kebab case")]
[group("management")]
validate name:
    openspec validate {{ name }} --strict

# List open changes.
[group("management")]
changes:
    openspec list

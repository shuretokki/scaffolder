# Create management folders in a fresh project.
[group("management")]
init:
    bd init --skip-agents --skip-hooks
    bd config set export.auto true
    openspec init --tools none
    okf-rs init --no-agent-files

[doc("Rebuild the issue database from .beads/issues.jsonl after a clone.")]
[group("management")]
bootstrap:
    bd bootstrap --yes

# List issues that are ready to start.
[group("management")]
ready:
    bd ready

# Write OpenSpec skills and commands for your agent tools. Git ignores this output.
[arg("tools", help="Comma-separated OpenSpec tool ids, or all")]
[group("management")]
skills tools="agents,claude":
    openspec init --tools {{ tools }}

# Export issues to the JSONL file.
[group("management")]
sync:
    bd export -o .beads/issues.jsonl

# Validate one change in strict mode.
[arg("name", pattern="[a-z0-9-]+", help="Change name in kebab case")]
[group("management")]
validate name:
    openspec validate {{ name }} --strict

# List open changes.
[group("management")]
changes:
    openspec list

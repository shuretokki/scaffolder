set working-directory := "../.."

# Create management folders in a fresh project.
[group("management")]
init:
    bd init --skip-agents --skip-hooks
    bd config set export.auto true
    openspec init --tools none

[doc("Rebuild the issue database from .beads/issues.jsonl after a clone.")]
[group("management")]
bootstrap:
    bd bootstrap --yes

# List issues that are ready to start.
[group("management")]
ready:
    bd ready

# Close issues and verify their state in Beads and GitHub.
[group("management")]
[positional-arguments]
[script("uv", "run", "--no-project", "--script")]
close *ids:
    import json
    import os
    import re
    import subprocess
    import sys

    def read_json(*command):
        return json.loads(subprocess.check_output(command, encoding="utf-8"))

    ids = sys.argv[1:]
    if not ids:
        raise SystemExit("Pass at least one Beads issue ID to close.")

    failed = False
    try:
        repo = read_json("bd", "config", "get", "github.repository", "--json")["value"] or os.environ.get("GITHUB_REPOSITORY", "")
        if repo and not os.environ.get("GITHUB_TOKEN"):
            os.environ["GITHUB_TOKEN"] = subprocess.check_output(["gh", "auth", "token"], encoding="utf-8").strip()
        subprocess.run(["bd", "close", "--force", "--reason", "Completed", "--", *ids], check=True)
        if repo:
            subprocess.run(["bd", "github", "sync", "--prefer-local", "--issues", ",".join(ids)], check=True)

        for issue_id in ids:
            issue, = read_json("bd", "show", "--json", "--", issue_id)
            if issue["status"] != "closed":
                print(f"{issue_id}: Beads reports {issue['status']}.", file=sys.stderr)
                failed = True

            ref = issue.get("external_ref") or ""
            if re.fullmatch(r"https://github\.com/[^/]+/[^/]+/issues/[0-9]+/?", ref):
                target = [ref]
            elif re.fullmatch(r"github:[0-9]+", ref):
                if not repo:
                    print(f"{issue_id}: Set github.repository to verify {ref}.", file=sys.stderr)
                    failed = True
                    continue
                target = [ref.removeprefix("github:"), "--repo", repo]
            else:
                continue

            state = read_json("gh", "issue", "view", *target, "--json", "state")["state"]
            if state != "CLOSED":
                print(f"{issue_id}: GitHub reports {state} for {ref}.", file=sys.stderr)
                failed = True
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from error

    raise SystemExit(failed)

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

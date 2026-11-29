## Context

PR #38 added the `web` value to `languages`. It enables `languages.javascript` with bun, ignore and attribute parts, exclusions for Nuxt folders, and a guarded CI job.
Nothing in those files fits a stack other than Nuxt. Names that stay generic would force a second rename when another web stack arrives.

## Decisions

- **Value `nuxt`, label `Nuxt (bun)`.** The value names the framework. The label keeps the package manager visible.
- **Rename the parts files.** Files `nuxt.gitignore` and `nuxt.gitattributes` match the value, as `python.*` does for Python.
- **Rename the job to `nuxt`.** Job ids double as required check names, so the id should name the stack.
- **No alias and no migration.** Copier choices have no alias syntax. Only Musubi holds the old answer, and it has no commit.
- **Capability name stays `web-language`.** OpenSpec has no rename for a capability. Requirement text changes, and the capability keeps its history.

## Risks / Trade-offs

- A project with `web` in its answers file may fail its next `copier update`. Task 2.3 tests what copier does, so the README task can record the fix.
- A search for `web` in old notes finds the earlier name. Archived changes stay as written.
- The rename lands after PR #38 shipped, so a release note should mention it. Knope builds the note from the commit.

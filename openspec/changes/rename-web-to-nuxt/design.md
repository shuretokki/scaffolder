## Context

PR #38 added the `web` value to `languages`. It enables `languages.javascript` with bun, ignore and attribute parts, exclusions for Nuxt folders, and a guarded CI job.
Nothing in those files fits a stack other than Nuxt. Generic names would force a second rename when another web stack arrives.

## Decisions

- **Value `nuxt`, label `Nuxt (bun)`.** Value names the framework. Label keeps the package manager visible.
- **Rename the parts files.** Files `nuxt.gitignore` and `nuxt.gitattributes` match the value, as `python.*` does for Python.
- **Rename the job to `nuxt`.** Job ids double as required check names. That makes the stack name the right id.
- **No alias and no migration.** Copier choices have no alias syntax. Only Musubi holds the old answer, and it has no commit.
- **Capability name stays `web-language`.** OpenSpec has no rename for a capability. Requirement text changes, and the capability keeps its history.

## Risks / Trade-offs

- Projects with `web` in their answers file lose the Nuxt parts on the next `copier update`, because copier drops the unknown answer. Fix: set `languages` to `nuxt` before updating.
- Searches for `web` in old notes find the earlier name. Archived changes stay as written.
- This rename lands after PR #38 shipped. A release note should mention it, and Knope builds that note from the commit.

## Context

Change `enforce-just` renders `justfile` for every answer, and PR #52 removed the Windows `clean` recipe.
Linux and macOS versions delete two folders that exist only in the devenv route.
Language folders are not covered on any system.

## Decisions

- **One recipe name.** `clean` stays the single entry point.
- **Operating system split by attribute.** Version `[unix]` deletes devenv and direnv folders plus language folders. Version `[windows]` exists only when a language adds folders.
- **Language folders come from answers.** Jinja conditionals write each list, as `.gitignore` parts do.
- **Folder lists stay short.** Each language names only folders that its own tool creates.
- **Prompts name the folders.** Contributors see what disappears before they confirm.

## Risks / Trade-offs

- Deleting `node_modules` and `.venv` forces a reinstall. Each confirm prompt warns about it.
- Projects with Windows and no language get no `clean` recipe at all.

## Open Questions

- None.

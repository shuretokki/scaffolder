## Context

Answer `tracker_tools` gates three tools and their files. Names such as `tracker.just` and `just tracker ready` repeat the word.
Copier drops answers that no longer exist in `copier.yml`. Each renamed key therefore resets to its default on update.

## Goals / Non-Goals

**Goals:**
- Use one word, `management`, for the answer, the module, the group and the docs.
- Prove the rename with tests in every render.

**Non-Goals:**
- Changing which tools the answer enables.
- Renaming the `br` issue tracker itself, which stays a tracker.

## Decisions

### New names
- Answer: `management_tools`.
- Module: `management.just`, called as `just management ready`.
- Group: `management`.
- Contributing section: "Management", which holds `br` for tasks and `openspec` for changes.

### No migration
Copier has no key rename on update. Copier `_migrations` could copy the old value, but only Musubi holds an answers file.
This change adds no migration. Musubi answers the new key once, and the README says so.

### CI recipe call
`checks.yml.jinja` calls `just tracker::ready` today, while the guide shows `just tracker ready`. Both forms work in `just`.
This change uses the space form everywhere, because it matches the docs.

### Order of work
Rename in one commit per layer: `copier.yml` and templates first, then tests, then specs. Run the full suite once at the end.

## Risks / Trade-offs

- Any missed `tracker` in a conditional leaves a section out of a render. Tests render both answer values and scan for the old word.
- Projects that skip the answer reset keep tools they turned off. The impact section names this.

## Open Questions

- None.

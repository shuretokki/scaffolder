# Design

## Context

Both trackers live in the repository. `openspec` holds the why and the what of a change. `br` holds status, priority and dependencies of each item.
Research on 2026-11-29 found roadmap tools such as `roadmark` and `SpecDeck`. Both are young, and both duplicate what `br` already stores.

## Goals / Non-Goals

**Goals:**
- Keep one ordered list of open work, inside `br`.
- Let both hooks stop special-casing a change that cannot finish.

**Non-Goals:**
- Choosing a roadmap tool. The owner can add one later as a view over `br`.
- Building the open items. Each item keeps its own change.

## Decisions

- **Order by priority first, then by dependency edges.** `br ready` then lists work in a valid order without a second file.
  Alternative: keep the ordered list in Markdown. That list goes stale, and a hook has to police it.
- **Archive with `--skip-specs`.** Its two requirements describe the workaround, and they should not become a standing spec.
- **Keep `--external-ref` only where an item has its own change.** A link to the `roadmap` change points at nothing after the archive.
- **Edit hooks in a separate repository.** The `.claude` repository has its own review, so that edit ships as its own pull request.

## Risks / Trade-offs

- Titles lose their `roadmap:` prefix, and old sessions that search by prefix find nothing. Descriptions keep the original text.
- `br` has no text field for the reason behind an order. Put the reason in the issue description.
- Hook edits and the archive must land together. A guard that still expects the change fails the turn.

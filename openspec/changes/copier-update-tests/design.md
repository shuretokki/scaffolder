# Design

## Context

Facts from the manual run on 2026-11-28:
- `copier update` needs a committed and tagged template.
- Dirty local templates fail, because `_commit` records a hash that the clone cannot check out.
- Local template paths must be absolute.
- `_tasks` run `devenv shell`. Each render therefore needs `devenv` on the machine.

## Goals / Non-Goals

**Goals:**
- Catch a template change that breaks `copier update`.
- Run on a developer machine and in CI with one command.

**Non-Goals:**
- No `nix develop` test of the stock `flake.nix`. Change `template-toolchain` dropped it.
- No Windows runner. Change `roadmap` task 3.1 owns that route.
- No test of `copier copy` output beyond what each flow needs.

## Decisions

Researched 2026-11-29.

- **`pytest-copie` 0.3.1 (MIT).** Owner choice on 2026-11-29. Its `copie.copy` takes a template path and a tag, and it cleans up after each test. Helper `copie.update` cannot change answers. Tests therefore call `copier.run_update` with `data` from `tests/conftest.py`.
  Alternative: shell scripts need only `copier`, `git` and `diff`. They add no Python project but test less comfortably.
  Alternative: `copier-template-tester` 3.0.0 (MIT) tests `copier copy` only. Its own docs say it skips `update`.
  Alternative: `pytest-copier` 0.4.1 is a proof of concept by its own note.
- **Python project in `tests/`.** `pyproject.toml` with `pytest` and `pytest-copie`, run through `uv` inside `devenv shell`. Its lock file is committed.
- **Scratch copy per test.** Each test commits and tags a copy of the template, then renders from its absolute path. Your working tree stays untouched.
- **Assertions are `git diff --stat` checks.** Each test names the files that may change.

## Risks / Trade-offs

- Python tests add a lock file and a second toolchain to a Nix repository. Change `roadmap` task 3.1 may add `just` recipes around them.
- Dirty template folders copy fine, then fail the update with "Unknown revision". Each test therefore renders from a committed and tagged scratch copy.
- `_tasks` call `devenv shell`, which is slow on a cold store. CI needs the devenv cache.
- Each test renders a full project. Three flows take a few minutes in total.

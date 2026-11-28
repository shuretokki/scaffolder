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

- **Shell script first.** It needs `copier`, `git` and `diff` only. This repository has no Python project to host a test suite.
  Alternative: `pytest-copie` 0.3.1 (MIT) has `copie.update` with `vcs_ref`. It adds Python, `pytest` and a lock file.
  Alternative: `copier-template-tester` 3.0.0 (MIT) tests `copier copy` only. Its own docs say it skips `update`.
  Alternative: `pytest-copier` 0.4.1 is a proof of concept by its own note.
- **Scratch copy per test.** `cp -r` the template, `git init`, commit, then `git tag v0.0.1`. Your working tree stays untouched.
- **Answers by flag.** `copier copy --defaults --data key=value` and `copier update --data key=value` keep the tests free of prompts.
- **Assertions are `git diff --stat` checks.** Each test names the files that may change.

## Risks / Trade-offs

- Shell scripts do not run on Windows. Change `roadmap` task 3.1 may swap them for `just` recipes later.
- `_tasks` call `devenv shell`, which is slow on a cold store. CI needs the devenv cache.
- Each test renders a full project. Three flows take a few minutes in total.

## Why

`copier update` is the reason to use a template, and nothing tests it.
Manual runs on 2026-11-28 showed that a dirty local template breaks the update.
Template changes can break projects that already rendered.

## What Changes

- Add a test run that renders a project, changes one answer, runs `copier update` and checks the result.
- Cover three flows: add a platform, add a language, turn `tracker_tools` off.
- Run the tests against a committed and tagged copy of the template, with an absolute path.
- Run the same tests in CI.

## Capabilities

### New Capabilities
- `template-update-tests`: answer changes after the first render are tested before they reach a project.

### Modified Capabilities
- None.

## Impact

- New `tests/` folder and a recipe or script in `devenv.nix`.
- `.github/workflows/checks.yml` gains one job.
- Roadmap group 1 (sc-jh3) closes when the tests pass.

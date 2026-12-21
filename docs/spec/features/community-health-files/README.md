---
format: https://specscore.md/feature-specification
status: Stable
---

# Feature: Community health files

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/community-health-files?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/community-health-files?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/community-health-files?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/community-health-files?op=request-change) |
**Status:** Stable
**Source Ideas:** —

## Summary

Each rendered project ships a code of conduct, contribution guide, and security policy.

## Problem

Every rendered project gets the community files GitHub looks for. Contributors then know the conduct rules, the contribution steps and the private way to report a vulnerability.

## Behavior

### Rendered projects ship a code of conduct

Every rendered project SHALL contain `.github/CODE_OF_CONDUCT.md`, built from the Contributor Covenant 3.0 text. Its reporting section SHALL name the contact the user gave.

### Rendered projects ship a contribution guide

Every rendered project SHALL contain `.github/CONTRIBUTING.md` with the project name, the branch and commit rules, and a link to the code of conduct.

### Rendered projects ship a security policy

Every rendered project SHALL contain `.github/SECURITY.md`. It SHALL tell reporters to use GitHub private vulnerability reporting and not to open a public issue.

### Existing projects receive the files on update

Running `copier update` SHALL add the three files to an older project without overwriting other files.

### Licence credit stays accurate

This repository SHALL credit the Contributor Covenant text as CC-BY-SA-4.0 and the other rendered community files as MIT. `reuse lint` SHALL pass.

### Scaffolder ships its own community health files

The Scaffolder repository SHALL ship its own security policy, pull request template, and issue forms for bug reports, feature requests, and documentation requests.
Its issue chooser SHALL allow blank issues and link to GitHub private vulnerability reporting.

## Acceptance Criteria

### Contact given

- **WHEN** the user sets `conduct_contact` to `conduct@example.org`.
- **THEN** the file names it as the reporting contact.
- **AND** no `NOTE:` text remains.

### Contact missing

- **WHEN** the user leaves `conduct_contact` empty.
- **THEN** copier asks the question again.
- **AND** no placeholder is rendered.

### Guide names the project

- **WHEN** the user renders with `project_name` set to `my-project`.
- **THEN** the guide mentions `my-project`.
- **AND** it links to `CODE_OF_CONDUCT.md`.

### Reporter reads the policy

- **WHEN** a reporter opens `.github/SECURITY.md`.
- **THEN** it names the Security tab and "Report a vulnerability".
- **AND** it asks for no public issue.

### Update of an older project

- **WHEN** the user runs `copier update` on an older project.
- **THEN** copier asks `conduct_contact` once.
- **AND** adds the three files.

### Licence check

- **WHEN** `reuse lint` runs on the repository.
- **THEN** it exits 0.
- **AND** `CODE_OF_CONDUCT.md.jinja` reports CC-BY-SA-4.0, not MIT.

### Contributors use Scaffolder's repository files

- **WHEN** a contributor inspects the Scaffolder repository's `.github/` directory.
- **THEN** the security policy names the latest release as the only supported version and directs reports to GitHub private vulnerability reporting.
- **AND** the pull request template lists the spec, checks, and render comparison for template changes.
- **AND** the issue configuration offers bug, feature, and documentation forms, keeps blank issues available, and links to private vulnerability reporting.

## Open Questions

None at this time.

---

This document follows the <https://specscore.md/feature-specification>

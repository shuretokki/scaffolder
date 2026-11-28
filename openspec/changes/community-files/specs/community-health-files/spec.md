# Spec Delta

## Purpose

Every rendered project gets the community files GitHub looks for. Contributors then know the conduct rules, the contribution steps and the private way to report a vulnerability.

## ADDED Requirements

### Requirement: Rendered projects ship a code of conduct
Every rendered project SHALL contain `.github/CODE_OF_CONDUCT.md`, built from the Contributor Covenant 3.0 text. Its reporting section SHALL name the contact the user gave.

#### Scenario: Contact given
- **WHEN** the user answers `conduct_contact` with `conduct@example.org`
- **THEN** the file names `conduct@example.org` as the way to report a violation
- **AND** no `[NOTE: describe your means of reporting here.]` text remains

#### Scenario: Contact missing
- **WHEN** the user leaves `conduct_contact` empty
- **THEN** copier asks the question again
- **AND** no placeholder is rendered

### Requirement: Rendered projects ship a contribution guide
Every rendered project SHALL contain `.github/CONTRIBUTING.md` with the project name, the branch and commit rules, and a link to the code of conduct.

#### Scenario: Guide names the project
- **WHEN** the user renders with `project_name` set to `my-project`
- **THEN** the guide mentions `my-project`
- **AND** it links to `CODE_OF_CONDUCT.md`

### Requirement: Rendered projects ship a security policy
Every rendered project SHALL contain `.github/SECURITY.md`. It SHALL tell reporters to use GitHub private vulnerability reporting and not to open a public issue.

#### Scenario: Reporter reads the policy
- **WHEN** a reporter opens `.github/SECURITY.md`
- **THEN** it names the Security tab and the "Report a vulnerability" button
- **AND** it asks them not to post details in a public issue

### Requirement: Existing projects receive the files on update
Running `copier update` SHALL add the three files to an older project without overwriting other files.

#### Scenario: Update of an older project
- **WHEN** the user runs `copier update` on a project rendered before this change
- **THEN** copier asks `conduct_contact` once
- **AND** the three files appear under `.github/`

### Requirement: Licence credit stays accurate
This repository SHALL credit the Contributor Covenant text as CC-BY-SA-4.0 and the other community files as MIT. `reuse lint` SHALL pass.

#### Scenario: Licence check
- **WHEN** `reuse lint` runs on the repository
- **THEN** it exits 0
- **AND** `CODE_OF_CONDUCT.md.jinja` reports CC-BY-SA-4.0, not MIT

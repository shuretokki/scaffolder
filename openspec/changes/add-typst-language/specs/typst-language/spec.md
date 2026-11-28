## ADDED Requirements

### Requirement: Typst is a language choice
Question `languages` SHALL offer Typst, and its answer SHALL decide whether the Typst toolchain renders.

#### Scenario: Typst selected
- **WHEN** `languages` includes `typst`.
- **THEN** `devenv.nix` lists `typst`, `typstyle`, `tinymist` and `bibtex-tidy`.
- **AND** the git hooks run the formatter check and the bibliography check.

#### Scenario: Typst not selected
- **WHEN** `languages` omits `typst`.
- **THEN** no rendered file names `typst`, `typstyle`, `tinymist` or `bibtex-tidy`.
- **AND** the rest of the toolchain is unchanged.

### Requirement: CI checks Typst sources
Every project that selects Typst SHALL run a `typst` job in `checks.yml`.

#### Scenario: Job content
- **WHEN** the workflow renders with Typst selected.
- **THEN** the job compiles each document, runs `tinymist lint` and runs `typstyle --check`.
- **AND** the job fails when any of the three fails.

#### Scenario: Workflow follows the repository rules
- **WHEN** the job renders.
- **THEN** every action is pinned to a full commit SHA.
- **AND** the job grants only `contents: read`.

### Requirement: Bibliography stays tidy
Projects that select Typst SHALL check `.bib` files with `bibtex-tidy` and SHALL offer a command that adds an entry from a DOI.

#### Scenario: Untidy bibliography
- **WHEN** a `.bib` file differs from its tidy form.
- **THEN** the hook fails and prints the difference.

#### Scenario: Add an entry
- **WHEN** the owner runs the `bib` script with a DOI.
- **THEN** the entry is fetched from the DOI, appended to the bibliography and tidied.
- **AND** a failed lookup leaves the file unchanged.

### Requirement: Update survives an answer change
Adding Typst with `copier update` SHALL add only the Typst files.

#### Scenario: Language added later
- **WHEN** a project rendered without Typst answers `typst` on update.
- **THEN** only Typst files and the shared ignore, attributes and answers files change.

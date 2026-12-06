## ADDED Requirements

### Requirement: Optional strict TypeScript toolchain

Scaffolder SHALL render the TypeScript toolchain, recipes, and hooks when the TypeScript language is selected.

#### Scenario: Check a fresh project

- **WHEN** a developer renders a project with TypeScript and installs its dependencies
- **THEN** `just check` runs the TypeScript checks against the starter project

#### Scenario: Validate commit messages

- **WHEN** a developer installs the rendered hooks and makes a commit
- **THEN** prek validates the message using Conventional Commits

#### Scenario: Leave TypeScript disabled

- **WHEN** a developer renders a project without TypeScript
- **THEN** the TypeScript files and checks are absent

#### Scenario: Update an existing project

- **WHEN** an existing project updates with its previous answers
- **THEN** Copier preserves downstream README edits and leaves TypeScript disabled

### Requirement: Editor defaults

Every render SHALL include a base EditorConfig. TypeScript renders SHALL set an 80-column maximum for JavaScript and TypeScript files.

#### Scenario: Format TypeScript

- **WHEN** oxfmt formats a TypeScript file
- **THEN** it uses the EditorConfig line length and its default double quotes

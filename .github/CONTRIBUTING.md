# Contributing to Scaffolder

Follow the [repository contribution steps](../README.md#contributing) for branches, checks, and OpenSpec changes.

## Add a template module

1. Create `parts/<kind>/<name>/` for your feature. Use `platforms`, `languages`, or `integrations` as the kind.
2. Register the module in `feature_modules` in [`copier.yml`](../copier.yml). For an existing answer, add one entry guarded by that answer. Add a Copier question or choice if users need a new answer. Registry order determines fragment order at each insertion point.
3. Add only the fragments that the feature needs. Each `modules.fragments(...)` call names a supported insertion point. Use the matching filename in your module. Match the indentation, line breaks, and separators of the surrounding output.
4. For complete output files, add `files.yml` with a mapping from each project-relative destination to the source relative to your module. Keep each destination unique. Use a `{% raw %}` block around literal GitHub Actions expressions in a Jinja source. Use text files that Copier can include as UTF-8.
5. Add `test.yml` with `answers` to enable the feature and `contains` mapping output paths to distinctive text. The suite renders each module alone and all modules together, then checks that a render with every module off has none of the listed files or text.

| Contribution | Insertion points |
| --- | --- |
| Nix packages and mise pins | `nix-packages.nix.jinja`, `mise-tools.toml.jinja` |
| Just modules, recipes and checks | `just-import.just.jinja`, `just-recipes.just.jinja`, `just-check-deps.just.jinja` |
| Git rules | `gitignore`, `gitattributes` |
| License paths | `reuse-tools.toml.jinja`, `reuse-generated.toml.jinja` |
| Guide sections | `contributing.md.jinja`, `agents-guide.md.jinja` |
| Renovate package rules | `renovate-rules.json.jinja` |

Recipe dependencies start with a space. Renovate fragments start with a comma because they extend the existing `packageRules` array. Each Git rules fragment gets a blank line before it. Add conditional configuration files through `files.yml`, and use the existing insertion points for shared configuration.

Run the template tests and `just check` using the commands in the [README](../README.md#contributing). Compare a render before and after the change when splitting or moving existing modules.

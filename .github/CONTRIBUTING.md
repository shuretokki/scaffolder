# Contributing to Scaffolder

Follow the [repository contribution steps](../README.md#contributing) for branches and checks. Write a change spec under `docs/spec/` before work that alters tools, recipes or checks. Use `docs/` as the SpecScore project root and run `just pm validate` to check the specs.

## Add a template module

1. Create `parts/<kind>/<name>/` for your feature. Use `platforms`, `languages`, or `integrations` as the kind.
2. Add one entry in [`copier.yml`](../copier.yml). For a platform or language, add a choice whose value matches the folder name. For an integration, add a Boolean question named `integration_<name>` before `feature_modules`, where `<name>` matches the folder. To use an existing answer, add a guarded entry to `feature_modules`.
3. Add only the fragments that the feature needs. Each `modules.fragments(...)` call names a supported insertion point. Use the matching filename in your module. Match the indentation, line breaks, and separators of the surrounding output.
4. For complete output files, add a plain YAML `files.yml` that maps each project-relative destination to the source relative to your module. Keep each destination unique. Use a `{% raw %}` block around literal GitHub Actions expressions in a Jinja source. Use text files that Copier can include as UTF-8.
5. Add `test.yml` with `answers` to enable the feature and `contains` mapping output paths to distinctive text. The suite renders each module alone and all modules together, then checks that a render with every module off has none of the listed files or text.

| Contribution | Insertion points |
| --- | --- |
| Nix packages and mise pins | `nix-packages.nix.jinja`, `mise-tools.toml.jinja` |
| Just modules, recipes and checks | `just-import.just.jinja`, `just-recipes.just.jinja`, `just-check-deps.just.jinja` |
| Git rules | `gitignore`, `gitattributes` |
| License paths | `reuse-tools.toml.jinja`, `reuse-generated.toml.jinja` |
| Guide sections | `contributing.md.jinja`, `agents-guide.md.jinja` |
| Renovate package rules | `renovate-rules.json.jinja` |
| Shared JavaScript development pins | `js-dev-dependencies.json.jinja` |
| Shared JavaScript package scripts | `package-scripts.json.jinja` |
| Optional TypeScript tool pins | `typescript-dev-dependencies.json.jinja` |
| TypeScript sample pins | `typescript-dependencies.json.jinja`, `typescript-sample-dev-dependencies.json.jinja` |
| Optional TypeScript formatting inputs | `typescript-format-ts-paths.just.jinja`, `typescript-format-json-paths.just.jinja` |
| Optional TypeScript testing recipes | `typescript-testing-recipes.just.jinja` |
| Optional TypeScript guide text | `typescript-coverage-guide.md.jinja`, `typescript-testing-guide.md.jinja` |

Write shared JavaScript fragments as double-quoted JSON properties without enclosing braces. Put a comma after every property, including each fragment's last property, and keep keys unique across active fragments. Both TypeScript's `package.json` and Nuxt's `.config/nuxt/package.json` use these fragments.

Recipe dependencies start with a space. Renovate fragments start with a comma because they extend the existing `packageRules` array. Each Git rules fragment gets a blank line before it. Add conditional configuration files through `files.yml`, and use the existing insertion points for shared configuration.

At each insertion point, module order follows `feature_modules`. The TypeScript testing recipe insertion uses the reverse order to keep `mutate` before `e2e`. Platform choices sort by value, language choices sort in reverse order by value, and `integration_<name>` questions sort by name after the existing integrations.

Give new integrations a default of `false`. When an integration splits out an existing language feature, use the versioned migration in `copier.yml` to seed the new answer for projects that already selected that language. Keep the new-copy default in the question. For example, `integration_e2e` and `integration_mutation` default to `false` for new TypeScript projects.

Edit the starter source, unit test and sample dependency pins under `parts/languages/typescript-sample/`. Set `skip_typescript_sample` to `true` to render TypeScript without this module. The answer defaults to `false` and persists on update.

Run the template tests and `just check` using the commands in the [README](../README.md#contributing). Compare a render before and after the change when splitting or moving existing modules.

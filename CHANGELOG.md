# Changelog

All notable changes to this project are listed in this file.
Versions follow [Semantic Versioning](https://semver.org/).

## 0.1.37 (2026-12-24)

### Features

- wrap code at 72 characters (#268)

## 0.1.36 (2026-12-24)

### Features

- check docstrings, svelte files and built pages (#266)

## 0.1.35 (2026-12-23)

### Features

- group config files by purpose (#261)

## 0.1.34 (2026-12-22)

### Fixes

- sync before checks on a fresh checkout (#257)

## 0.1.33 (2026-12-22)

### Features

- tighten strict css policy (#255)

### Fixes

- install specscore from release binaries (#254)

## 0.1.32 (2026-12-22)

### Features

- check nix files in lint (#251)

## 0.1.31 (2026-12-22)

### Features

- check shell code in just recipes (#248)

## 0.1.30 (2026-12-22)

### Fixes

- accept framework starter files (#247)

## 0.1.29 (2026-12-22)

### Fixes

- pass checks in fresh projects (#245)

## 0.1.28 (2026-12-22)

### Fixes

- encode copyright holder in REUSE.toml (#242)

## 0.1.27 (2026-12-22)

### Fixes

- include app types in setup guidance (#240)

## 0.1.26 (2026-12-22)

### Features

- analyze just recipes in lint (#237)

### Fixes

- check typed SvelteKit routes (#238)

## 0.1.25 (2026-12-22)

### Features

- add opt-in storybook catalogs (#226)

## 0.1.24 (2026-12-22)

### Fixes

- close gaps in frontend options (#234)

## 0.1.23 (2026-12-21)

### Fixes

- keep push credentials out of git config (#199)

## 0.1.22 (2026-12-21)

### Features

- add optional design token generation (#224)

## 0.1.21 (2026-12-21)

### Features

- add separate tailwind source lint (#228)

## 0.1.20 (2026-12-21)

### Features

- add asset budgets and css reports (#227)
- add opt-in effect backend (#229)

### Fixes

- lint component styles in strict mode (#223)

## 0.1.19 (2026-12-20)

### Features

- add optional Svelte integration (#221)

## 0.1.18 (2026-12-17)

### Features

- add ruff lint and format checks

## 0.1.17 (2026-12-15)

### Features

- add optional strict style checks

## 0.1.16 (2026-12-14)

### Features

- share lint and analysis tools with typescript

## 0.1.15 (2026-12-10)

### Features

- move the answers file under .config (#197)

## 0.1.14 (2026-12-10)

### Features

- make browser and mutation testing and the starter sample optional (#195)

## 0.1.13 (2026-12-09)

### Features

- add pm triage recipe and mirror issues (#192)

## 0.1.12 (2026-12-09)

### Fixes

- merge the release pull request directly when it is already clean (#187)

## 0.1.11 (2026-12-09)

### Fixes

- end prepare-release cleanly when nothing is releasable and wait for checks (#179)

## 0.1.10 (2026-12-09)

### Fixes

- run depcruise on node and bound linux checks (#175)

## 0.1.9 (2026-12-09)

### Fixes

- authenticate git during the windows issue database bootstrap (#174)

## 0.1.8 (2026-12-08)

### Features

- run Windows image builds through WSL (#164)

## 0.1.7 (2026-12-07)

### Fixes

- title release commits as chore: release (#155)

## 0.1.6 (2026-12-07)

### Features

- build named flake image packages (#151)

## 0.1.5 (2026-12-07)

### Fixes

- install dependencies and check typescript (#140)

## 0.1.4 (2026-12-07)

### Fixes

- remap broken specscore index links (#139)

## 0.1.3 (2026-12-06)

### Fixes

- repair native windows shells, hooks and ci (#130)

## 0.1.2 (2026-12-06)

### Features

- pin dotagents in mise for windows (#123)

## 0.1.1 (2026-12-06)

### Features

- add the strict language module (#120)
- use specscore under docs (#122)

## 0.1.0 (2026-12-06)

### Breaking Changes

- share contributor packages and drop okf (#101)

### Features

- move modules to .config/just, add image and close recipes (#108)

### Fixes

- run shared recipes on native Windows (#99)

## 0.0.6 (2026-12-02)

### Features

- add nix-built container development (#95)

## 0.0.5 (2026-11-29)

### Features

- add a recipe that writes the openspec skills (#83)

### Fixes

- skip installed agent skills in the yaml and spelling checks (#81)

## 0.0.4 (2026-11-29)

### Features

- render a readme from the upstream template (#70)
- add the question line to the rendered readme (#74)
- add a table of contents to the rendered readme (#75)
- add agent skills and mcp recipes (#77)
- add the release question with knope (#79)

### Fixes

- allow the justfile change in the nuxt update test (#78)

## 0.0.3 (2026-11-29)

### Features

- render the justfile for every project (#48)
- add the agent guide to rendered projects (#55)
- clean language folders on every system (#59)

### Fixes

- list the justfile in the licence file for every project (#54)

## 0.0.2 (2026-11-29)

### Features

- add the web language (#38)
- add the renovate question (#40)
- add the markdown lint (#42)
- add the secret scan (#43)
- add the windows route (#36)
- rename the web language to nuxt (#44)

## 0.0.1 (2026-11-28)

### Features

- add boilerplate for github files, ignore rules and flake (#1)
- add the check toolchain and tracker tools (#13)
- add renovate to this repository (#29)
- add knope release flow to this repository (#32)

### Fixes

- enable lock file maintenance in renovate (#30)
- drop persisted credentials from prepare release (#34)

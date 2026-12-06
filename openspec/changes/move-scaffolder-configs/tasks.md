## 1. Relocate configs

- [x] 1.1 Move the repository tool configs and mise lockfiles and sidecars into `.config/`.
- [x] 1.2 Move the repository Renovate config into `.github/` and assert that the render has no root copy.
- [x] 1.3 Update recipes, workflow paths, license metadata and contributor documentation that refer to the old paths.

## 2. Verify

- [x] 2.1 Compare configured tool behavior and resolved mise versions before and after relocation.
- [x] 2.2 Run the shared checks, workflow audits and full template suite on Windows.
- [x] 2.3 Validate Renovate in the checkout and in a rendered project, and verify Copier updates.

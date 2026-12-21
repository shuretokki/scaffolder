---
format: https://specscore.md/feature-specification
status: Implementing
---

# Feature: Optional Effect backend

> [SpecScore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/effect-backend?op=explore) | [Edit](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/effect-backend?op=edit) | [Ask question](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/effect-backend?op=ask) | [Request change](https://specscore.studio/app/github.com/shuretokki/scaffolder/spec/features/effect-backend?op=request-change) |
**Status:** Implementing
**Source Ideas:** —

## Summary

TypeScript projects can opt into a standalone Bun server with an Effect HTTP contract.

## Problem

Projects that need an HTTP service must set up a runtime, request validation, API documentation and client types.

## Behavior

### Generation and setup

`integration_effect_backend` SHALL default to off and require TypeScript. With this option on, Copier SHALL render a private package under `backend/`, including when `framework: sveltekit` is selected. With this option off, or without TypeScript, Copier SHALL omit this package.

This package SHALL use Bun 1.3.13, TypeScript 7.1.1-rc, Effect 4.2.1 and `@effect/platform-bun` 4.2.1. It SHALL own its manifest, TypeScript configuration and dependency lock. Its setup and checks SHALL run separately from root package commands.

### HTTP contract

This server SHALL listen on `127.0.0.1:3001` by default. Importing its API contract SHALL open no listener.

| Route | Behavior |
| --- | --- |
| `GET /health` | Return `{"status":"healthy"}`. |
| `POST /greet` | Decode a JSON object with a string `name` and return `{"message":"Hello, <name>!"}`. Return HTTP 400 for a numeric `name`. |
| `GET /openapi.json` | Serve an OpenAPI document generated from both route schemas. |

## Acceptance Criteria

### Update with defaults

- **WHEN** an existing TypeScript project updates with default answers.
- **THEN** it gains no backend files.

### Enable this option

- **WHEN** a TypeScript project enables this option on copy or update.
- **THEN** it receives a standalone Bun package and setup instructions.

### SvelteKit isolation

- **WHEN** TypeScript and SvelteKit are selected together.
- **THEN** root dependencies and framework files match a render with this option off.
- **AND** root TypeScript checks and staged JavaScript hooks exclude backend inputs.

### HTTP test

- **WHEN** Bun tests exercise this package on a scoped loopback listener.
- **THEN** its generated client calls both routes, numeric names receive HTTP 400, and OpenAPI includes both routes.

## Open Questions

None at this time.

---

This document follows <https://specscore.md/feature-specification>.

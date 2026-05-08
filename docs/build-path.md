# Build Path

`Build path` is the route for technical implementation work.

Use it for:

- coding
- debugging
- refactoring
- tests
- codebase mapping
- technical implementation
- local proof-of-concept work

## Default Flow

```text
orchestrator -> explorer -> analyst -> worker -> reviewer -> orchestrator
```

The orchestrator can scale this down for small, clear edits:

```text
orchestrator -> worker -> reviewer
```

It can scale up for unfamiliar systems, security-sensitive work, release-facing changes, cross-repo changes, or mixed docs-plus-code work.

## Routing Questions

Before implementation begins, ask:

- What files or modules are likely involved?
- What behavior needs to change?
- What should not change?
- What tests or validation prove the change?
- Is any part of the work security-sensitive or regression-prone?

## Review Dimensions

Use specialized review when the work warrants it:

- `Correctness`: Does the change satisfy the intended behavior and edge cases?
- `Security`: Does it affect auth, permissions, secrets, data handling, shell behavior, or network exposure?
- `Completeness`: Are code, tests, docs, config, and cleanup handled?
- `Regression`: Could existing user paths, integrations, or shared interfaces break?

## Local Model Eligibility

A local helper model may support Build path as:

- explorer
- analyst

It should not edit files, perform final review, make production release decisions, or own security conclusions.

## Output

A good Build path output includes:

- summary of changes
- files changed
- validation run
- risks or limitations
- follow-up work, if any

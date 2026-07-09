# Examples

## Think Path Example

Prompt:

```text
Think path: compare these three vendor options and recommend the best path for a six-month pilot.
```

Likely route:

```text
orchestrator -> explorer -> analyst -> writer -> decision-reviewer -> reviewer -> orchestrator
```

Safe Lane:

- Intake if decision criteria or source of truth are unclear.
- Review before final recommendation.

Local helper:

- Eligible for source inventory and first-pass option extraction.

## Build Path Example

Prompt:

```text
Build path: fix the failing checkout discount test and keep the change narrow.
```

Likely route:

```text
orchestrator -> worker -> reviewer -> orchestrator
```

Safe Lane:

- Usually no intake if the failing test is clear.
- Review after patch and validation.

Local helper:

- Usually unnecessary. Could help map files if the codebase is unfamiliar.

## Mixed Work Example

Prompt:

```text
Build path: update the API behavior and revise the public docs so the examples match.
```

Likely route:

```text
orchestrator -> intake -> fanout -> worker/writer -> reviewer -> orchestrator
```

Safe Lane:

- Intake clarifies code and docs source of truth.
- Fanout separates implementation from docs if writes do not overlap.
- Review checks behavior, docs accuracy, and regressions.

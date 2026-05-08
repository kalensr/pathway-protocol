# Safe Lane

Safe Lane is the guardrail layer for complex or high-trust work.

It is made of three gates:

- `Intake`: clarify the work before routing.
- `Fanout`: decompose work before delegation.
- `Review`: validate output before trust.

Use Safe Lane when it adds clarity, safety, or quality. Skip it when it only adds ceremony.

## Intake

Use Intake when any of these are unclear:

- goal
- scope
- source of truth
- deliverable
- work type
- risk
- validation bar

Intake produces a bounded brief:

```text
Goal:
Work Type:
Scope:
Source Of Truth:
Deliverable:
Recommended Lane:
Risks / Unknowns:
Validation Bar:
```

## Fanout

Use Fanout when the work is large enough to consider parallel subagents or separate workstreams.

Fanout creates a dependency map:

| Node | Goal | Depends On | Reads | Writes | Risk | Validation | Done Condition |
| --- | --- | --- | --- | --- | --- | --- | --- |

A node can run in parallel only when:

- it has no unresolved dependencies
- it has no overlapping write set with another ready node
- it has bounded scope
- it has explicit validation
- it has a reversible outcome
- it has a clear artifact to return

Keep final synthesis and final review serialized.

## Review

Use Review when final trust matters.

Review checks:

- correctness
- regressions
- security and safety
- missing validation
- synthesis quality
- source fidelity
- readiness

The review output should lead with findings, then state residual risk and readiness.

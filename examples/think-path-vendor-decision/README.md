# Think Path Example: Vendor Decision

## Prompt

```text
Think path: compare three vendor options and recommend the best six-month pilot.
```

## Route

```text
orchestrator -> intake -> explorer -> analyst -> writer -> decision-reviewer -> reviewer -> orchestrator
```

## Why This Route

- The deliverable is a recommendation.
- Criteria and source authority may be unclear.
- The final answer affects a decision.

## Safe Lane

- Intake: yes, if criteria are not supplied.
- Fanout: maybe, if each vendor has a large source set.
- Review: yes, for decision quality and source fidelity.

For this decision-facing full route, the Decision Reviewer supplements the standard Reviewer.

## Local Helper

Eligible for source inventory and first-pass option extraction.

Not eligible for final recommendation.

## Completed Artifact

See [routing-record.example.json](routing-record.example.json).

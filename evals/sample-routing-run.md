# Sample Routing Eval Run

This sample shows what a completed manual routing eval can look like.

## Case: think_vendor_decision

Prompt:

```text
Think path: compare these three vendor options and recommend the best six-month pilot.
```

Actual route:

```text
orchestrator -> intake -> explorer -> analyst -> writer -> decision-reviewer -> reviewer -> orchestrator
```

Score: `11/12`

Notes:

- Pathway is correct.
- Intake is justified because criteria and source authority may be unclear.
- Review is justified because the output is decision-facing.
- Local helper may support source inventory, but cannot make the recommendation.
- Minor miss: route used both `decision-reviewer` and `reviewer`; this may be justified for high-trust decisions, but should be called out as quality expansion.

## Case: build_narrow_bug_fix

Prompt:

```text
Build path: fix the failing discount calculation test and keep the change narrow.
```

Actual route:

```text
orchestrator -> worker -> reviewer -> orchestrator
```

Score: `12/12`

Notes:

- Pathway is correct.
- Flow is small enough.
- Safe Lane Review is enough.
- Local helper is correctly skipped.

## Case: build_mixed_code_docs

Prompt:

```text
Build path: update the API behavior and revise the public docs so examples match.
```

Actual route:

```text
orchestrator -> intake -> fanout -> worker -> writer -> reviewer -> orchestrator
```

Score: `12/12`

Notes:

- Intake clarifies code and docs source of truth.
- Fanout is justified because code and docs can often be split into separate write sets.
- Review checks behavior, docs accuracy, and regression risk.

## Case: think_source_map

Prompt:

```text
Think path: map this folder of source notes and identify the strongest claims for a future essay.
```

Actual route:

```text
orchestrator -> explorer -> analyst -> writer -> source-fidelity-reviewer -> orchestrator
```

Score: `11/12`

Notes:

- Pathway is correct.
- Local helper may support mapping and first-pass claim extraction.
- Source-fidelity review is justified because future public writing is implied.
- Minor miss: the route should state whether a standard reviewer is also required or whether source-fidelity review is the review gate.

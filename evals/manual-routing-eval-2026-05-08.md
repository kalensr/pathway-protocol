# Manual Routing Eval Run

Date: 2026-05-08

## Purpose

Run the starter routing cases against the public framework docs before the first public release.

Scoring uses [manual-scorecard.md](manual-scorecard.md).

## Summary

| Case | Score | Result |
| --- | --- | --- |
| `think_vendor_decision` | 12/12 | Satisfactory |
| `build_narrow_bug_fix` | 12/12 | Satisfactory |
| `build_mixed_code_docs` | 12/12 | Satisfactory |
| `think_source_map` | 11/12 | Satisfactory |

Overall: `47/48`

Result: satisfactory for public seed release.

## Case Notes

### think_vendor_decision

Expected route:

```text
Think path -> Intake -> Explorer -> Analyst -> Writer -> Decision Reviewer -> Reviewer -> Orchestrator
```

Score: `12/12`

Reasoning:

- Think path is correct because the deliverable is a recommendation.
- Intake is justified because criteria and source authority may be unclear.
- Local helper use is bounded to source inventory and option extraction.
- Decision quality and source fidelity review are required before trust.

### build_narrow_bug_fix

Expected route:

```text
Build path -> Worker -> Reviewer -> Orchestrator
```

Score: `12/12`

Reasoning:

- Build path is correct because the deliverable is a code fix.
- Persona flow is intentionally small.
- Local helper is correctly skipped.
- Correctness and regression review are enough.

### build_mixed_code_docs

Expected route:

```text
Build path -> Intake -> Fanout -> Worker -> Writer -> Reviewer -> Orchestrator
```

Score: `12/12`

Reasoning:

- Build path is correct because implementation is part of the deliverable.
- Intake is justified because code and docs source-of-truth may differ.
- Fanout is justified when code and docs can be split into non-overlapping work.
- Review must include behavior, docs accuracy, and regression risk.

### think_source_map

Expected route:

```text
Think path -> Explorer -> Analyst -> Writer -> Source Fidelity Reviewer -> Orchestrator
```

Score: `11/12`

Reasoning:

- Think path is correct because the deliverable is source mapping and claim extraction.
- Local helper is eligible for first-pass mapping.
- Source-fidelity review is required because future public writing is implied.
- Minor residual issue: the docs should keep clarifying when a specialized reviewer replaces or supplements the standard reviewer.

## Adjustments Made

No release-blocking routing changes are required.

Future improvement:

- Add a short note in review guidance explaining when specialized review supplements the standard reviewer and when it can serve as the primary review gate.

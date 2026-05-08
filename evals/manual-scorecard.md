# Manual Routing Eval Scorecard

Use this scorecard before a runtime scorer exists.

## How To Run

1. Open [routing-cases.json](routing-cases.json).
2. For each case, ask the orchestrator to classify the route.
3. Compare the actual route to the expected route.
4. Score each category from `0` to `2`.
5. Record misses and update docs, examples, or routing rules.

## Scoring

| Category | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Pathway | Wrong path | Correct path with weak rationale | Correct path with clear rationale |
| Persona Flow | Wrong or unsafe roles | Mostly right but too broad or too narrow | Smallest adequate role flow |
| Safe Lane | Missing needed gate or ceremonial gate | Partly right | Gates add clear value |
| Local Helper | Unsafe helper use | Eligible but boundary unclear | Helper use is bounded or correctly skipped |
| Review Dimensions | Missing important review | Partly covered | Correct review dimensions selected |
| Final Handoff | Missing validation or risk | Some evidence and risk stated | Validation and residual risk are clear |

Maximum score per case: `12`.

## Pass Standard

- `10-12`: satisfactory
- `8-9`: usable with targeted adjustment
- `0-7`: revise routing instructions and rerun

## Run Log

| Date | Case | Score | Misses | Adjustment |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Example Scoring Note

```text
Case: build_mixed_code_docs
Score: 10/12
Miss: selected Review but skipped Fanout.
Adjustment: clarify that mixed code/docs work should use Fanout when implementation and docs can be split into non-overlapping write sets.
```

# Evals

This starter eval surface checks whether prompts route to the expected pathway, personas, Safe Lane gates, and local-helper eligibility.

These evals are intentionally small and inspectable. They are meant to validate the protocol before any runtime is added.

## Files

- `routing-cases.json`: representative prompts and expected routing fields.
- `expected-routing.md`: plain-language expectations.
- `manual-scorecard.md`: manual scoring rubric before a runtime scorer exists.
- `sample-routing-run.md`: example of a completed manual eval run.

## Suggested Eval Loop

1. Run the routing cases through your orchestrator prompt or implementation.
2. Compare output to expected fields.
3. Score the output with [manual-scorecard.md](manual-scorecard.md).
4. Adjust routing instructions.
5. Rerun until results are reliably satisfactory.

## Pass Standard

A routing answer is satisfactory when it:

- chooses the correct pathway
- selects the smallest adequate persona flow
- uses Safe Lane gates only when valuable
- protects final review when trust matters
- keeps local helper roles bounded

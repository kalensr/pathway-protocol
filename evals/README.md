# Evals

This eval surface checks whether public fixtures route to the expected pathway, orchestration mode, personas, Safe Lane gates, and local-helper eligibility. It also checks the synthetic proof records used by the examples.

These evals are intentionally small and inspectable. They are meant to validate the protocol before any runtime is added.

## Files

- `routing-cases.json`: representative prompts and expected routing fields.
- `run-routing-evals.py`: standard-library deterministic routing-fixture runner.
- `run-full-task-evals.py`: standard-library synthetic-record runner.
- `check-public-artifacts.py`: JSON, local Markdown-link, and public-marker check.
- `schemas/`: public schemas used as readable field contracts.
- `reports/`: committed reports generated from synthetic fixtures.
- `expected-routing.md`: plain-language expectations.
- `manual-scorecard.md`: manual scoring rubric before a runtime scorer exists.
- `sample-routing-run.md`: example of a completed manual eval run.

## Suggested Eval Loop

1. Run `python3 evals/run-routing-evals.py`.
2. Run `python3 evals/run-full-task-evals.py`.
3. Run `python3 evals/check-public-artifacts.py`.
4. Use [manual-scorecard.md](manual-scorecard.md) when evaluating a real adaptation of the protocol.
5. Adjust routing instructions or fixtures with a documented reason.
6. Rerun the deterministic checks.

## Optional Model Adapter

`run-model-adapter.py` accepts a command through `PATHWAY_MODEL_EVAL_COMMAND`. It is a convenience adapter for an adopter's own model experiment and is intentionally excluded from the required public validation path. The repository does not assume a model, service, account, or local installation.

## Pass Standard

A routing answer is satisfactory when it:

- chooses the correct pathway
- selects the smallest adequate persona flow
- uses Safe Lane gates only when valuable
- protects final review when trust matters
- keeps local helper roles bounded

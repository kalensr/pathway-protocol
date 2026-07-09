# Definition Of Done

Use this DoD for framework changes.

## General Change

A change is done when:

- the concept is explained in the relevant doc
- the operator path is clear in [CODEX_HANDOFF.md](../CODEX_HANDOFF.md)
- at least one example or template reflects the change
- JSON validates when JSON files change
- private-path and private-detail scans pass
- the final handoff states validation and residual risk

## New Routing Rule

A routing rule is done when:

- the trigger condition is clear
- the expected persona flow is clear
- Safe Lane use is stated as required, optional, or skipped
- local-helper eligibility is stated
- review dimensions are stated
- one eval case or example covers the rule

## Public Release

The repo is public-release ready when:

- [publication-checklist.md](publication-checklist.md) is complete
- at least one manual routing eval run is documented
- the license decision is made
- the README and Codex handoff agree on the quick-start path
- examples can be followed without private context
- `python3 evals/run-routing-evals.py` passes
- `python3 evals/run-full-task-evals.py` passes
- synthetic examples state what they do not prove

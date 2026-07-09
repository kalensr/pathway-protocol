# Codex Handoff

Use this file when a new Codex session, contributor, or operator enters the repo cold.

## What This Repo Is

Pathway Protocol is a docs-first framework for routing AI work across agents, models, reasoning levels, and review gates.

It is built around two user-facing triggers:

- `Think path`: research, synthesis, decisions, strategy, writing, and knowledge work.
- `Build path`: code, debugging, tests, implementation, refactoring, and technical proof-of-concept work.

The protocol is not a runtime. It is a repeatable operating pattern with docs, personas, templates, examples, and runnable deterministic evals.

## First 5 Minutes

1. Read this file.
2. Read [README.md](README.md).
3. Choose `Think path` or `Build path`.
4. Open the matching guide:
   - [Think path](docs/think-path.md)
   - [Build path](docs/build-path.md)
5. Choose `inline`, `standard`, or `full` before creating artifacts.
6. For `full` work, copy [templates/routing-record.json](templates/routing-record.json). For `standard` work, use a short receipt when it adds value. Keep `inline` work artifact-free.
7. If the task is unclear, use [templates/intake-brief.md](templates/intake-brief.md).
8. If the task is large enough for subagents, use [templates/dependency-map.md](templates/dependency-map.md).
9. Before trusting a result that needs review, use [templates/review-report.md](templates/review-report.md).

## First 30 Minutes

Use this path to test whether the framework is working for a real task:

1. Pick one realistic task.
2. Write the user prompt using `Think path` or `Build path`.
3. Choose `inline`, `standard`, or `full` before creating artifacts.
4. For `full` work, fill a routing record. For `standard` work, use a short receipt when it helps. Keep `inline` work artifact-free.
5. Select the smallest adequate persona flow.
6. Decide whether Safe Lane Intake, Fanout, or Review is needed.
7. Decide whether a local model helper lane is eligible.
8. Produce the work artifact.
9. Review the work when the route requires review.
10. Classify the final result as `ready`, `ready_with_notes`, or `not_ready`.
11. Compare a reusable route against [evals/routing-cases.json](evals/routing-cases.json) and [evals/manual-scorecard.md](evals/manual-scorecard.md).

For the repository fixtures and synthetic proof records, run:

```bash
python3 evals/run-routing-evals.py
python3 evals/run-full-task-evals.py
python3 evals/check-public-artifacts.py
```

The optional model adapter is separate from the required checks. It never makes a private runtime dependency part of the public path.

## Paste-Ready Starter Prompts

### New Think Path Run

```text
Think path: Use Pathway Protocol in this repo. First classify the task, fill a routing record, decide whether Safe Lane is needed, then produce the requested brief with facts, assumptions, recommendation, review result, and residual risk separated.
```

### New Build Path Run

```text
Build path: Use Pathway Protocol in this repo. First classify the task, fill a routing record, decide whether Safe Lane is needed, make the smallest safe change, validate it, then produce a findings-first review and final handoff.
```

### Framework Adoption Run

```text
Think path: Help me adapt Pathway Protocol to my own workflow. Use the docs and examples in this repo, then produce a one-page adoption plan with trigger phrases, persona flow, Safe Lane rules, local-helper boundaries, eval cases, and first-week rollout steps.
```

### Eval Run

```text
Think path: Run the routing cases in evals/routing-cases.json manually. For each case, produce the predicted route, compare it with expected routing, score it using evals/manual-scorecard.md, and recommend any documentation changes needed to improve reliability.
```

## How To Choose A Path

Use `Think path` when the deliverable is a recommendation, synthesis, decision, memo, research brief, or narrative.

Use `Build path` when the deliverable is a code change, test change, technical diagnosis, proof of concept, or implementation plan.

Choose the smallest orchestration mode that protects the work:

- `inline`: a tiny, low-risk task; no durable record.
- `standard`: a moderate task that needs validation and a short receipt.
- `full`: multi-step, multi-repo, release-facing, or high-risk work; use a durable routing record and review gates.

Use Safe Lane Intake when the scope, source of truth, deliverable, risk, or validation bar is unclear.

Use Safe Lane Fanout when work can be split into dependency-safe nodes.

Use Safe Lane Review when the output will be trusted for a decision, handoff, merge, release, or public claim.

## Local Model Helper Boundary

A local helper model may support:

- source mapping
- bounded analysis
- first-pass drafting

It must not own:

- orchestration
- implementation
- security review
- final review
- final user-facing conclusions

Every local-helper handoff should be classified as:

- `accepted`
- `revised`
- `rejected`

## What Good Looks Like

A good Pathway run has:

- a clear trigger
- a routing record for full work
- a small enough persona flow
- Safe Lane gates only where they add value
- local-helper use only inside bounded roles
- review before trust
- a final handoff that states validation and residual risk

Use [docs/definition-of-done.md](docs/definition-of-done.md) when changing the framework itself.

## Where To Look

- [docs/concept.md](docs/concept.md): system idea
- [docs/think-path.md](docs/think-path.md): knowledge-work routing
- [docs/build-path.md](docs/build-path.md): technical-work routing
- [docs/safe-lane.md](docs/safe-lane.md): Intake, Fanout, Review
- [docs/local-model-helper-lane.md](docs/local-model-helper-lane.md): bounded local model use
- [docs/definition-of-done.md](docs/definition-of-done.md): completion standard for framework changes
- [personas/README.md](personas/README.md): role contracts
- [templates/](templates): reusable artifacts
- [examples/](examples): worked examples
- [evals/](evals): runnable routing and synthetic proof-record evals

## Do Not Publish Until

- [docs/publication-checklist.md](docs/publication-checklist.md) is complete.
- A license is chosen.
- Private implementation details have been scanned out.
- The deterministic eval commands pass.
- The synthetic records and public-release review are current.

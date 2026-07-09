# Pathway Protocol

A lightweight protocol for routing AI work across agents, models, reasoning levels, and review gates.

Created by [Kalen Howells](https://www.kalenhowellsr.com).

Pathway Protocol is the public implementation companion to the [Pathway Routing pattern](https://kalensr.github.io/agentic-operating-patterns/patterns/pathway-routing/) in [Agentic Operating Patterns](https://kalensr.github.io/agentic-operating-patterns/implementations/).

Pathway Protocol starts from a practical problem: agentic work turns one request into many kinds of work. Some subtasks need deep reasoning. Some need a careful reviewer. Some need only a bounded source map, a first-pass outline, or an optional helper. Treating every subtask as if it needs the same level of effort is expensive and hard to scale.

The protocol gives solo builders and small teams a repeatable way to decide:

- what kind of work is being requested
- which agents or personas should handle it
- where sequential work is required
- where parallel work is safe
- when to use a local model helper lane
- when a review gate is required before trust

## Core Triggers

Use two memorable front doors:

- `Think path`: research, synthesis, decision briefs, requirements discovery, strategy, writing, and knowledge work.
- `Build path`: coding, debugging, refactoring, tests, technical implementation, codebase mapping, and proof-of-concept work.

The trigger is not the whole system. It is the user-facing shortcut into dynamic routing.

## Quick Start

If you are new to the repo, start with [CODEX_HANDOFF.md](CODEX_HANDOFF.md).

Fast path:

1. Pick a real task.
2. Choose `Think path` or `Build path`.
3. Choose `inline`, `standard`, or `full` based on the task's risk and handoff needs.
4. For `full` work, fill [templates/routing-record.json](templates/routing-record.json). For `standard` work, a short receipt is enough. `inline` work needs no durable record.
5. Use [Safe Lane](docs/safe-lane.md) only if intake, fanout, or review adds value.
6. Compare a reusable route against [evals/manual-scorecard.md](evals/manual-scorecard.md).

To run the public proof loop from a clean clone:

```bash
python3 evals/run-routing-evals.py
python3 evals/run-full-task-evals.py
python3 evals/check-public-artifacts.py
```

These deterministic checks validate public fixtures and synthetic records. They do not benchmark a model or prove production performance.

## Core Ideas

![Pathway Protocol multi-agent orchestration map](assets/pathway-protocol-multi-agent-orchestration.png)

- Route intelligence to the work instead of sending every task through one expensive path.
- Keep the orchestrator accountable for final judgment.
- Use role separation only when it improves quality, evidence, or speed.
- Use Safe Lane gates when scope, dependency, or trust risk justifies them.
- Treat local models as helper lanes, not final authority.
- Make the workflow evalable with routing cases, run records, and review reports.
- Improve the protocol from its own misses.

## Self-Improvement Loop

Pathway Protocol is designed to learn from use. Each run should leave enough evidence to improve the next run:

```text
route -> execute -> review -> score -> adjust -> rerun
```

Use [templates/routing-record.json](templates/routing-record.json) to capture the route, [templates/review-report.md](templates/review-report.md) to capture findings, and [evals/manual-scorecard.md](evals/manual-scorecard.md) to score routing quality. When a run misses, update the relevant doc, example, template, or eval case so the framework becomes more reliable over time.

## Repository Map

- `docs/`: concept docs and operating guidance.
- `personas/`: role contracts for the orchestrator and subagents.
- `templates/`: reusable markdown and JSON artifacts.
- `examples/`: worked examples for Think path, Build path, and local-model helper use.
- `evals/`: runnable deterministic routing and proof-record evals.
- `CODEX_HANDOFF.md`: five-minute onboarding path for new users and Codex sessions.

## Start Here

1. Read [Codex Handoff](CODEX_HANDOFF.md).
2. Read [Concept](docs/concept.md).
3. Choose [Think Path](docs/think-path.md) or [Build Path](docs/build-path.md).
4. Use [Safe Lane](docs/safe-lane.md) when the work needs intake, fanout, or review.
5. Use [Local Model Helper Lane](docs/local-model-helper-lane.md) when a local model can safely support bounded first-pass work.
6. Capture full-work decisions with [routing-record.json](templates/routing-record.json).

## Diagrams

- [Multi-agent orchestration map](assets/pathway-protocol-multi-agent-orchestration.png)
- [Safe Lane workflow map](assets/safe-lane-protocols-workflow.png)

## Status

This is a docs-first public framework. It proves that a reader can inspect the routing method, run the included fixture checks, and trace two synthetic proof records. It does not provide an installable runtime package, publish private run material, or prove production outcomes.

Release: `0.1.0`

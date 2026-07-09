# Concept

Pathway Protocol is a multi-agent orchestration pattern for routing AI work by task type, risk, evidence needs, and cost.

The core claim is simple: agentic workflows create an opportunity to use different levels of intelligence for different parts of the work. A single powerful model can often do the whole task, but that does not mean it should carry every subtask at the same reasoning level.

## The Problem

Before agentic workflows, many builders used a flat pattern:

```text
human -> one prompt -> one model -> one answer
```

That pattern is easy to use, but it hides the shape of the work. Research, planning, implementation, review, and synthesis get collapsed into one model call or one long chat.

Agentic workflows expose the work as a sequence or graph:

```text
request -> source mapping -> analysis -> execution -> review -> synthesis
```

That creates a new design choice. The builder can assign each part of the workflow to the right agent, model, and reasoning level.

## The Principle

Use just enough intelligence for the task at hand.

This does not mean using weaker systems everywhere. It means preserving the strongest models for the moments that need them most:

- scoping ambiguous work
- resolving contradictions
- making implementation decisions
- reviewing security, correctness, or source fidelity
- synthesizing final user-facing conclusions

Lower-risk work can often be handled by a bounded helper:

- source inventory
- first-pass outline
- option extraction
- basic comparison
- draft review checklist

## The Pattern

Pathway Protocol uses:

- two triggers: `Think path` and `Build path`
- three orchestration modes: `inline`, `standard`, and `full`
- an artifact policy that keeps tiny work lightweight and durable work reviewable
- one accountable orchestrator
- reusable personas
- conditional Safe Lane gates
- optional local model helper lane
- run records and evals

The goal is not agent sprawl. The goal is controlled delegation.

## Orchestration Modes

Choose the smallest mode that protects quality and makes the result reviewable.

| Mode | Use when | Artifact policy |
|---|---|---|
| `inline` | The task is tiny, familiar, bounded, and low risk. | No durable record. |
| `standard` | The task benefits from validation and a short closeout. | A concise receipt or final summary. |
| `full` | The task is multi-step, multi-repo, release-facing, high risk, or needs durable handoff. | A routing record, validation evidence, and review result. |

A resolver layer can suggest relevant skills, artifacts, tools, and review dimensions for substantive work. It is guidance for the orchestrator, not a separate runtime or final authority.

The protocol also uses an artifact brake as a simple rule: do not create a record, plan, or report unless the task's risk, ambiguity, or handoff need justifies it.

## Accountability

The orchestrator owns:

- routing
- scope
- source-of-truth decisions
- final review
- final synthesis
- user-facing answer

Subagents support the work. They do not replace final judgment.

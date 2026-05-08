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
- one accountable orchestrator
- reusable personas
- conditional Safe Lane gates
- optional local model helper lane
- run records and evals

The goal is not agent sprawl. The goal is controlled delegation.

## Accountability

The orchestrator owns:

- routing
- scope
- source-of-truth decisions
- final review
- final synthesis
- user-facing answer

Subagents support the work. They do not replace final judgment.

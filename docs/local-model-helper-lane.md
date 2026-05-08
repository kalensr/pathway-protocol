# Local Model Helper Lane

The local model helper lane is an optional way to use a local open-weight model for bounded first-pass work.

The public pattern is model-agnostic. A builder may run the helper lane through MLX, Ollama, LM Studio, llama.cpp, or another local inference stack.

## Purpose

The helper lane exists to reduce unnecessary frontier-model usage while preserving quality.

It is good for:

- source mapping
- extraction
- first-pass analysis
- first-pass outlines
- option lists
- draft checklists

It is not good for:

- final authority
- security review
- release decisions
- final user-facing conclusions
- unsupported claims
- direct code edits without review

## Boundary Rule

```text
Local models may draft, explore, and analyze. The orchestrator decides.
```

## Recommended Role Boundaries

Allowed:

- `explorer`
- `analyst`
- first-pass `writer`

Blocked:

- `orchestrator`
- `worker`
- `reviewer`
- specialized reviewers
- final decision-maker

## Handoff Standard

Every local-model handoff should be classified by the orchestrator:

- `accepted`: usable as-is
- `revised`: useful but corrected or tightened
- `rejected`: not used

Record why, especially when the handoff affects a recommendation.

## Public Architecture

```text
orchestrator
  -> optional local helper role
  -> bounded handoff
  -> orchestrator review
  -> accepted, revised, or rejected
  -> final synthesis
```

The local helper lane is a cost and throughput tool. It is not a substitute for accountability.

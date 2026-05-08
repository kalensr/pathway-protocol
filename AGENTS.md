# AGENTS.md

## Purpose

This repository is a public-safe framework workspace for Pathway Protocol.

## Working Rules

- Keep public-facing files free of private paths, hostnames, credentials, company references, and raw internal prompts.
- Treat private implementation docs and blog drafts as background material, not text to copy directly.
- Prefer docs-first changes until the framework needs a runtime.
- Keep examples generic and inspectable.
- Keep evals small enough that a reader can understand why each route is expected.
- Keep [CODEX_HANDOFF.md](CODEX_HANDOFF.md) current whenever onboarding, evals, examples, or routing rules change.
- When adding or changing a concept, update at least one example or template so the repo remains usable by a new operator.

## Quality Bar

- Validate JSON files after editing.
- Check for private-path leaks before handoff.
- Keep the local model helper lane framed as optional and bounded.
- Keep the orchestrator accountable for final judgment.
- Preserve the cold-start path: a new user should be able to understand what to read, what to copy, and how to run a first manual eval within five minutes.
- Do not add runtime code until the docs-first framework is internally consistent and the manual eval loop is clear.

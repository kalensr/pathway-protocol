# Specialized Reviewers

Use specialized reviewers when the task has a clear risk dimension.

## Review Chain Rule

A specialized reviewer supplements the standard `reviewer` for full, high-risk, release-facing, or externally trusted work. For a bounded standard task, one named specialized reviewer may serve as the review gate when the routing record says why and the orchestrator records the result. The orchestrator always reconciles review findings before final synthesis.

## Security Reviewer

Checks:

- auth
- permissions
- secrets
- data handling
- injection
- shell behavior
- network exposure

## Regression Reviewer

Checks:

- shared interfaces
- existing user paths
- integrations
- backward compatibility
- migration risk

## Source Fidelity Reviewer

Checks:

- unsupported claims
- source priority
- contradictions
- caveats
- uncertainty

## Decision Reviewer

Checks:

- criteria fit
- tradeoffs
- recommendation quality
- residual risk
- decision reversibility

## Local Helper Eligibility

Not eligible. Specialized review is a trust gate.

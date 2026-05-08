# Specialized Reviewers

Use specialized reviewers when the task has a clear risk dimension.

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

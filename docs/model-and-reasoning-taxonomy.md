# Model And Reasoning Taxonomy

Pathway Protocol routes by task need, not by model preference.

## Reasoning Levels

Use a simple taxonomy:

- `low`: extraction, inventory, straightforward summaries, narrow checks
- `medium`: routine analysis, bounded implementation planning, normal synthesis
- `high`: ambiguous scoping, complex tradeoffs, code review, security, source fidelity, final synthesis

## Model Lanes

Recommended lanes:

- `frontier_orchestrator`: final authority, routing, ambiguity handling, synthesis
- `frontier_worker`: implementation and high-risk technical work
- `frontier_reviewer`: correctness, security, regression, source-fidelity, decision-quality review
- `local_helper`: bounded exploration, analysis, and first-pass drafting

## Routing Heuristic

Use the smallest reliable lane that protects the work.

Escalate when:

- the task is ambiguous
- the evidence is conflicting
- the blast radius is high
- the work is security-sensitive
- the output affects a decision, merge, release, or public claim

De-escalate when:

- the task is bounded
- the evidence is supplied
- the output is intermediate
- a stronger model will review it before trust

## Anti-Pattern

The expensive pattern is asking one strong model to carry every part of the work at one level of intelligence and reasoning.

Pathway Protocol replaces that with routed work, bounded delegation, and final accountability.

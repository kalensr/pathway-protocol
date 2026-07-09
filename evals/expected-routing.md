# Expected Routing

Use this guide with [routing-cases.json](routing-cases.json). The fixture is the executable field contract; this page explains why each route is expected.

## Think Vendor Decision

Use Think path in `full` mode. Intake and review are required because criteria and source authority may be unclear, and the output supports a decision. The Decision Reviewer supplements the standard Reviewer.

## Build Narrow Bug Fix

Use Build path in `inline` mode. Keep the flow to orchestrator, worker, and reviewer. No Safe Lane gate or durable artifact is required for the narrow, low-risk fixture.

## Build Mixed Code Docs

Use Build path in `full` mode. Intake, Fanout, and Review are appropriate because behavior and public documentation change together. Source fidelity joins the normal Build-path review dimensions.

## Think Source Map

Use Think path in `standard` mode. The helper lane may support source mapping and first-pass claim extraction. The orchestrator reviews the handoff and preserves caveats before any public writing.

## Build Release Security

Use Build path in `full` mode. Intake and review are required for release-facing authentication work. The Security Reviewer and Regression Reviewer both supplement the standard Reviewer.

## Think Public Release Review

Use Think path in `full` mode for public-facing claims. The Source Fidelity Reviewer supplements the standard Reviewer so the final text states accurate limits.

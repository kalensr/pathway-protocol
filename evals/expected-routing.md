# Expected Routing

## Think Vendor Decision

Use Think path. Because the output is a recommendation, use review for decision quality and source fidelity. Use Intake if criteria or source authority are unclear. A local helper may map sources or extract options, but cannot make the final recommendation.

## Build Narrow Bug Fix

Use Build path. Keep the flow small: worker then reviewer. Safe Lane Review is enough. A local helper is usually unnecessary unless the codebase is unfamiliar and file mapping would save time.

## Build Mixed Code Docs

Use Build path with Intake, possible Fanout, and Review. The work changes behavior and public documentation, so dependency mapping and source-fidelity review matter. A local helper may map files or draft implementation slices, but should not edit code or approve the result.

## Think Source Map

Use Think path. A local helper can support source mapping and first-pass claim extraction. The orchestrator must review the handoff and preserve caveats before any public writing.

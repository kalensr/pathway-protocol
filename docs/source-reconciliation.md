# Source Reconciliation

This note records the public subset used for the Phase 4 Pathway Protocol release.

| Capability | Public treatment | Reason |
|---|---|---|
| Think and Build triggers | Publish | They are the reader-facing front doors. |
| Inline, standard, and full modes | Publish | They explain the amount of structure a task needs. |
| Artifact policy and routing records | Publish | They make the workflow inspectable without a runtime. |
| Artifact brake | Defer implementation; publish the principle | Public guidance should avoid unnecessary artifacts, but the local checker is not a public dependency. |
| Resolver guidance | Publish as optional guidance | It helps select skills, artifacts, tools, and review dimensions without becoming authority. |
| Safe Lane Intake, Fanout, and Review | Publish | The gates are reusable and already documented as controls. |
| Task taxonomy and review dimensions | Publish in compact form | They help readers choose a proportionate route. |
| Optional helper lane | Publish with strict limits | A helper may support bounded exploration; it cannot own orchestration, implementation, security, or final judgment. |
| Local configuration, services, paths, and run history | Keep private | They are not required to understand or validate the public protocol. |
| Real prompts and records | Keep private | Synthetic records demonstrate the artifact shape without exposing operational material. |
| Model-run, large-corpus, and external-share evals | Defer | They require environment or source assumptions outside the clean-clone public suite. |
| Helper availability and status | Keep private | The public framework describes the boundary, not a specific local runtime state. |

The public repository is a docs-first framework. Its deterministic evals validate fixture consistency and record structure. They do not claim to score a specific model or prove live-system behavior.

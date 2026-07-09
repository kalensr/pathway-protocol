# Publication Checklist

Use this before making the framework public.

## Content

- [x] The README explains the problem without relying on private context.
- [x] `CODEX_HANDOFF.md` lets a new user or Codex session get oriented in five minutes.
- [x] Think path and Build path are understandable to a new reader.
- [x] Safe Lane gates are described as conditional, not ceremonial.
- [x] Local model helper lane is framed as optional and bounded.
- [x] Examples show concrete usage.
- [x] Evals are small enough to inspect.
- [x] At least one completed routing record example exists.
- [x] At least one completed review report example exists.

## Safety

- [x] No private filesystem paths.
- [x] No hostnames or machine names.
- [x] No credentials, tokens, or local endpoint details.
- [x] No private company references.
- [x] No proprietary issue IDs.
- [x] No raw internal prompt dumps.

## Repo Readiness

- [x] Choose a license.
- [x] Add contribution guidance if external contributors are expected.
- [x] Add a changelog once releases begin.
- [x] Decide whether the repo stays docs-first or grows into a runtime package.
- [x] Run the deterministic routing and synthetic-record evals.
- [x] Run the public-artifact check for JSON, local Markdown links, and common private markers.
- [x] Run the documented eval commands from a clean clone.
- [x] Complete the public scrub scan and release review.

## Evidence

- License: `MIT`, see [../LICENSE](../LICENSE).
- Contribution guidance: [../CONTRIBUTING.md](../CONTRIBUTING.md).
- Changelog: [../CHANGELOG.md](../CHANGELOG.md).
- Public release review: [../PUBLIC_RELEASE_REVIEW.md](../PUBLIC_RELEASE_REVIEW.md).
- Deterministic routing eval: [../evals/reports/routing-evals-report.md](../evals/reports/routing-evals-report.md).
- Synthetic-record eval: [../evals/reports/full-task-evals-report.md](../evals/reports/full-task-evals-report.md).
- Public-artifact check: [../evals/reports/public-artifact-check-report.md](../evals/reports/public-artifact-check-report.md).
- Release validation receipt: [../evals/reports/release-validation-2026-07-09.md](../evals/reports/release-validation-2026-07-09.md).
- Historical manual eval: [../evals/manual-routing-eval-2026-05-08.md](../evals/manual-routing-eval-2026-05-08.md).
- Public scrub and clean-clone evidence: [../PUBLIC_RELEASE_REVIEW.md](../PUBLIC_RELEASE_REVIEW.md).
- Launch goal and DoD: [public-launch-goal.md](public-launch-goal.md).

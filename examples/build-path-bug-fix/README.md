# Build Path Example: Bug Fix

## Prompt

```text
Build path: fix the failing discount calculation test and keep the patch narrow.
```

## Route

```text
orchestrator -> worker -> reviewer -> orchestrator
```

## Why This Route

- The failure is specific.
- The desired blast radius is narrow.
- A final review still matters before handoff.

## Safe Lane

- Intake: no, unless the failing behavior is unclear.
- Fanout: no.
- Review: no Safe Lane gate. The normal Reviewer still checks the narrow patch before handoff.

## Local Helper

Usually not needed. Eligible for file mapping only if the codebase is unfamiliar.

## Completed Artifacts

- [routing-record.example.json](routing-record.example.json)
- [review-report.example.md](review-report.example.md)

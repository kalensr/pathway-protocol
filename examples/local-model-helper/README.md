# Local Model Helper Example

## Prompt

```text
Think path: map the source documents and identify the main claims before I write the memo.
```

## Route

```text
orchestrator -> local-helper explorer -> orchestrator review -> analyst -> writer -> reviewer -> orchestrator
```

## Helper Task

```text
Map supplied sources. Return a list of documents, main claims, contradictions, and open questions. Do not make the final recommendation.
```

## Handoff Classification

- `accepted`: the map is accurate and complete enough to use.
- `revised`: useful, but the orchestrator corrects or tightens it.
- `rejected`: not reliable enough to use.

## Boundary

The local helper reduces first-pass effort. It does not own the final memo.

## Completed Artifact

See [routing-record.example.json](routing-record.example.json).

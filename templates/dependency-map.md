# Dependency Map

| Node | Goal | Depends On | Reads | Writes | Risk | Validation | Done Condition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A |  |  |  |  |  |  |  |

## Parallel Eligibility

A node can run in parallel only when:

- no unresolved dependencies
- no overlapping write set
- bounded scope
- explicit validation
- reversible outcome
- clear return artifact

## Serialized Work

List work that must stay sequential.

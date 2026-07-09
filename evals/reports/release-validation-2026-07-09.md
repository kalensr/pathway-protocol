# Release Validation Receipt

Date: 2026-07-09

This receipt records the candidate-branch validation that supports the public release review.

## Commands And Results

| Command | Result |
|---|---|
| `python3 evals/run-routing-evals.py` | Passed: 6 routing cases. |
| `python3 evals/run-full-task-evals.py` | Passed: 2 synthetic records. |
| `python3 evals/check-public-artifacts.py` | Passed: JSON, local Markdown links, and common private markers. |
| `git diff --check` | Passed. |
| Clean clone, then the three commands above | Passed without required private runtime dependencies. |

The required release path is deterministic and uses the Python standard library. The optional model adapter is not part of this receipt.

#!/usr/bin/env python3
"""Validate public routing fixtures without external packages or runtime services."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = ROOT / "routing-cases.json"
REQUIRED = {"pathway", "orchestration_mode", "personas", "safe_lane", "local_helper_eligible_roles", "review_dimensions"}
VALID_PATHWAYS = {"think", "build"}
VALID_MODES = {"inline", "standard", "full"}
VALID_HELPER_ROLES = {"explorer", "analyst", "writer"}


def main() -> int:
    cases = json.loads(CASES.read_text())
    failures = []
    for case in cases:
        expected = case.get("expected", {})
        missing = REQUIRED - expected.keys()
        if missing:
            failures.append(f"{case.get('id', '<unknown>')}: missing {sorted(missing)}")
            continue
        if expected["pathway"] not in VALID_PATHWAYS:
            failures.append(f"{case['id']}: invalid pathway")
        if expected["orchestration_mode"] not in VALID_MODES:
            failures.append(f"{case['id']}: invalid orchestration mode")
        for field in ("personas", "safe_lane", "review_dimensions"):
            if not isinstance(expected[field], list) or not expected[field]:
                failures.append(f"{case['id']}: {field} must be a non-empty list")
        helper_roles = expected["local_helper_eligible_roles"]
        if not isinstance(helper_roles, list):
            failures.append(f"{case['id']}: local_helper_eligible_roles must be a list")
        elif not set(helper_roles).issubset(VALID_HELPER_ROLES):
            failures.append(f"{case['id']}: local helper roles must be bounded helper roles")
    report = ROOT / "reports" / "routing-evals-report.md"
    status = "PASS" if not failures else "FAIL"
    report.write_text("# Routing Eval Report\n\n" + f"Result: {status}\n\nCases checked: {len(cases)}\n\n" + ("All fixture contracts are internally consistent.\n" if not failures else "## Failures\n\n" + "\n".join(f"- {item}" for item in failures) + "\n"))
    print(f"{status}: {len(cases)} routing cases checked")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())

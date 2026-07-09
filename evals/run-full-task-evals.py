#!/usr/bin/env python3
"""Validate the public synthetic proof records without external packages."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RECORDS = ROOT.parent / "examples" / "run-records"
REQUIRED = {"record_type", "synthetic", "prompt", "route", "validation", "review", "final_status", "does_not_prove"}
ROUTE_REQUIRED = {"pathway", "task_type", "risk", "orchestration_mode", "artifact_policy", "persona_flow", "safe_lane"}
VALID_MODES = {"inline", "standard", "full"}
VALID_ARTIFACT_POLICIES = {"none", "short-receipt", "durable-artifacts"}


def main() -> int:
    files = sorted(RECORDS.glob("**/*.json"))
    failures = []
    pathways = {"build", "think"}
    seen = set()
    for path in files:
        record = json.loads(path.read_text())
        missing = REQUIRED - record.keys()
        if missing:
            failures.append(f"{path.relative_to(ROOT.parent)}: missing {sorted(missing)}")
            continue
        if record["record_type"] != "synthetic_pathway_run" or record["synthetic"] is not True:
            failures.append(f"{path.relative_to(ROOT.parent)}: record must be explicitly synthetic")
        route = record["route"]
        if not isinstance(route, dict) or route.get("pathway") not in pathways:
            failures.append(f"{path.relative_to(ROOT.parent)}: invalid pathway")
        else:
            seen.add(route["pathway"])
            missing_route = ROUTE_REQUIRED - route.keys()
            if missing_route:
                failures.append(f"{path.relative_to(ROOT.parent)}: route missing {sorted(missing_route)}")
            if route.get("orchestration_mode") not in VALID_MODES:
                failures.append(f"{path.relative_to(ROOT.parent)}: invalid orchestration mode")
            if route.get("artifact_policy") not in VALID_ARTIFACT_POLICIES:
                failures.append(f"{path.relative_to(ROOT.parent)}: invalid artifact policy")
            for field in ("persona_flow", "safe_lane"):
                if not isinstance(route.get(field), list) or not route[field]:
                    failures.append(f"{path.relative_to(ROOT.parent)}: {field} must be a non-empty list")
        if not isinstance(record["validation"], list) or not record["validation"]:
            failures.append(f"{path.relative_to(ROOT.parent)}: validation must be a non-empty list")
        review = record["review"]
        if not isinstance(review, dict) or not review.get("dimensions") or not review.get("result"):
            failures.append(f"{path.relative_to(ROOT.parent)}: incomplete review result")
        if record["final_status"] not in {"complete", "blocked"}:
            failures.append(f"{path.relative_to(ROOT.parent)}: invalid final status")
        if not record["does_not_prove"]:
            failures.append(f"{path.relative_to(ROOT.parent)}: missing limitation")
    missing_paths = pathways - seen
    if missing_paths:
        failures.append(f"missing synthetic record for {sorted(missing_paths)}")
    report = ROOT / "reports" / "full-task-evals-report.md"
    status = "PASS" if not failures else "FAIL"
    report.write_text("# Synthetic Proof Record Report\n\n" + f"Result: {status}\n\nRecords checked: {len(files)}\n\n" + ("Each required public record is synthetic and includes the required route, validation, review, status, and limitation fields.\n" if not failures else "## Failures\n\n" + "\n".join(f"- {item}" for item in failures) + "\n"))
    print(f"{status}: {len(files)} synthetic records checked")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())

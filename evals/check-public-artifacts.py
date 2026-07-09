#!/usr/bin/env python3
"""Check public JSON, local Markdown links, and common private-path markers."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
PRIVATE_MARKERS = (
    "/" + "Users/",
    "~/" + ".codex/",
    "localhost" + ":",
    "127.0.0" + ".1:",
)
TEXT_ROOTS = ("docs", "evals", "examples", "personas", "templates")


def files_with(suffix: str):
    for name in TEXT_ROOTS:
        yield from (ROOT / name).rglob(f"*{suffix}")
    if suffix == ".md":
        yield ROOT / "README.md"
        yield ROOT / "CODEX_HANDOFF.md"
        yield ROOT / "PUBLIC_RELEASE_REVIEW.md"


def main() -> int:
    failures = []
    json_files = sorted(files_with(".json"))
    markdown_files = sorted(files_with(".md"))
    for path in json_files:
        try:
            json.loads(path.read_text())
        except json.JSONDecodeError as error:
            failures.append(f"{path.relative_to(ROOT)}: invalid JSON ({error.msg})")
    for path in markdown_files:
        text = path.read_text()
        for marker in PRIVATE_MARKERS:
            if marker in text:
                failures.append(f"{path.relative_to(ROOT)}: contains private marker {marker}")
        for target in MARKDOWN_LINK.findall(text):
            target = target.strip().strip("<>").split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (path.parent / target).resolve().exists():
                failures.append(f"{path.relative_to(ROOT)}: broken local link {target}")
    report = ROOT / "evals" / "reports" / "public-artifact-check-report.md"
    status = "PASS" if not failures else "FAIL"
    report.write_text(
        "# Public Artifact Check Report\n\n"
        f"Result: {status}\n\n"
        f"JSON files checked: {len(json_files)}\n\n"
        f"Markdown files checked: {len(markdown_files)}\n\n"
        + ("JSON, local Markdown links, and common private-path markers passed.\n"
           if not failures else "## Failures\n\n" + "\n".join(f"- {item}" for item in failures) + "\n")
    )
    print(f"{status}: {len(json_files)} JSON and {len(markdown_files)} Markdown files checked")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate the structure and declared status of an educational PDF coverage matrix."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

ALLOWED = {"planned", "covered", "partial", "not_covered", "excluded"}
ALLOWED_DEPTH = {"explain", "derive", "demonstrate", "practise", "reference"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix", type=Path, help="Coverage matrix JSON")
    parser.add_argument("--allow-partial", action="store_true", help="Report incomplete items without failing")
    parser.add_argument("--report", type=Path, help="Optional Markdown report path")
    args = parser.parse_args()

    try:
        payload = json.loads(args.matrix.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read JSON matrix: {exc}", file=sys.stderr)
        return 2

    if not isinstance(payload, dict) or not isinstance(payload.get("topics"), list):
        print("ERROR: matrix must be an object containing a topics array", file=sys.stderr)
        return 2

    issues: list[str] = []
    ids: set[str] = set()
    topics = payload["topics"]
    for i, topic in enumerate(topics, 1):
        prefix = f"Topic {i}"
        if not isinstance(topic, dict):
            issues.append(f"{prefix}: entry must be an object")
            continue
        tid = str(topic.get("id", "")).strip()
        title = str(topic.get("title", "")).strip()
        status = str(topic.get("status", "")).strip().lower()
        if not tid:
            issues.append(f"{prefix}: missing id")
        elif tid in ids:
            issues.append(f"{prefix} ({tid}): duplicate id")
        ids.add(tid)
        if not title:
            issues.append(f"{prefix} ({tid or 'no id'}): missing title")
        if not str(topic.get("learning_objective", "")).strip():
            issues.append(f"{prefix} ({tid or title}): missing learning_objective")
        if not str(topic.get("section", "")).strip():
            issues.append(f"{prefix} ({tid or title}): missing target section")
        if not str(topic.get("source", "")).strip():
            issues.append(f"{prefix} ({tid or title}): missing source/syllabus reference")
        depth = topic.get("depth", [])
        if not isinstance(depth, list) or not depth or any(str(d).lower() not in ALLOWED_DEPTH for d in depth):
            issues.append(f"{prefix} ({tid or title}): depth must contain one or more of {', '.join(sorted(ALLOWED_DEPTH))}")
        if status not in ALLOWED:
            issues.append(f"{prefix} ({tid or title}): invalid status {status!r}; allowed: {', '.join(sorted(ALLOWED))}")
            continue
        pages = topic.get("pdf_pages", [])
        if not isinstance(pages, list) or any(not isinstance(p, int) or p < 1 for p in pages):
            issues.append(f"{prefix} ({tid}): pdf_pages must be a list of positive 1-based page numbers")
            pages = []
        if status == "covered":
            if not pages:
                issues.append(f"{prefix} ({tid}): marked covered but has no final PDF page numbers")
            if not str(topic.get("evidence", "")).strip():
                issues.append(f"{prefix} ({tid}): marked covered but has no evidence (section/figure/example/equation/exercise)")
        elif status == "excluded" and not str(topic.get("notes", "")).strip():
            issues.append(f"{prefix} ({tid}): excluded item requires a rationale in notes")
        elif status in {"planned", "partial", "not_covered"}:
            issues.append(f"{prefix} ({tid}): incomplete status is {status}")

    if not topics:
        issues.append("No topics found; an empty matrix cannot establish coverage")

    incomplete = [x for x in issues if "incomplete status" in x]
    hard_issues = [x for x in issues if x not in incomplete]
    covered = sum(1 for t in topics if isinstance(t, dict) and str(t.get("status", "")).lower() == "covered")
    excluded = sum(1 for t in topics if isinstance(t, dict) and str(t.get("status", "")).lower() == "excluded")
    total = len(topics)
    report_lines = [
        f"# Coverage validation: {payload.get('subject', 'Unspecified subject')}",
        "",
        f"- Scope source: {payload.get('scope_source', 'Not specified')}",
        f"- Required items: {total}",
        f"- Covered: {covered}",
        f"- Excluded with rationale: {excluded}",
        f"- Incomplete or structurally invalid items: {len(issues)}",
        "",
        "## Findings",
        "",
    ]
    report_lines.extend([f"- {item}" for item in issues] or ["- No structural/status issues found."])
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print(f"Scope: {payload.get('subject', 'Unspecified subject')} | items={total} covered={covered} excluded={excluded}")
    for item in issues:
        print(f"- {item}")
    if hard_issues:
        print("FAIL: fix structural errors before release")
        return 2
    if incomplete and not args.allow_partial:
        print("FAIL: required items remain incomplete")
        return 1
    print("PASS: matrix is structurally valid; semantic coverage still requires source-to-PDF review")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

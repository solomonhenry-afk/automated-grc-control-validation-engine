#!/usr/bin/env python3
"""
Lighthouse Technology — Automated GRC Control Validation Engine
Domain 4 / Task 2 / Phase C

Reads:
  - controls/control_catalog.json
  - evidence/evidence_inventory.json

Writes:
  - output/control_validation_results.json
  - output/control_validation_results.csv
  - output/control_validation_summary.json
"""

import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONTROL_CATALOG = BASE_DIR / "controls" / "control_catalog.json"
EVIDENCE_INVENTORY = BASE_DIR / "evidence" / "evidence_inventory.json"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_JSON = OUTPUT_DIR / "control_validation_results.json"
OUTPUT_CSV = OUTPUT_DIR / "control_validation_results.csv"
OUTPUT_SUMMARY = OUTPUT_DIR / "control_validation_summary.json"


def load_json(path: Path) -> dict:
    """Load JSON data from a file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def validation_status(evidence_items: list) -> tuple[str, str]:
    """
    Determine control status based on available evidence.

    PASS: 2 or more available evidence items
    PARTIAL: 1 available evidence item
    FAIL: no available evidence items
    """
    available = [
        item for item in evidence_items
        if item.get("status", "").lower() == "available"
    ]

    if len(available) >= 2:
        return "PASS", "Required control evidence is available and traceable."
    if len(available) == 1:
        return "PARTIAL", "Only one evidence item is available; additional validation evidence is required."
    return "FAIL", "No available evidence was mapped to this control."


def main() -> None:
    """Execute automated evidence-based control validation."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    catalog = load_json(CONTROL_CATALOG)
    inventory = load_json(EVIDENCE_INVENTORY)

    controls = catalog.get("controls", [])
    evidence_items = inventory.get("evidence_items", [])

    results = []

    for control in controls:
        control_id = control["control_id"]
        mapped_evidence = [
            evidence for evidence in evidence_items
            if evidence.get("control_id") == control_id
        ]

        status, finding = validation_status(mapped_evidence)

        available_count = sum(
            1 for evidence in mapped_evidence
            if evidence.get("status", "").lower() == "available"
        )

        result = {
            "validation_id": f"VAL-{control_id}",
            "validation_timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "control_id": control_id,
            "control_name": control["control_name"],
            "control_domain": control["domain"],
            "control_owner": control["owner"],
            "validation_type": control["validation_type"],
            "risk_if_failed": control["risk_if_failed"],
            "mapped_evidence_count": len(mapped_evidence),
            "available_evidence_count": available_count,
            "validation_status": status,
            "finding": finding,
            "recommended_action": (
                "Maintain evidence and schedule periodic revalidation."
                if status == "PASS"
                else "Collect additional evidence and validate the control implementation."
                if status == "PARTIAL"
                else "Investigate the control gap and initiate remediation."
            ),
            "evidence_ids": [
                evidence["evidence_id"] for evidence in mapped_evidence
            ],
            "framework_mappings": control["framework_mappings"]
        }

        results.append(result)

    status_counts = Counter(result["validation_status"] for result in results)

    summary = {
        "report_name": "Lighthouse Technology Control Validation Summary",
        "task": "Domain 4 Task 2 - Automated GRC Control Validation Engine",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_controls": len(results),
        "pass_count": status_counts.get("PASS", 0),
        "partial_count": status_counts.get("PARTIAL", 0),
        "fail_count": status_counts.get("FAIL", 0),
        "control_assurance_percentage": round(
            (status_counts.get("PASS", 0) / len(results) * 100) if results else 0,
            2
        ),
        "results_file": str(OUTPUT_JSON.relative_to(BASE_DIR))
    }

    with OUTPUT_JSON.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)

    with OUTPUT_SUMMARY.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    csv_fields = [
        "validation_id",
        "validation_timestamp_utc",
        "control_id",
        "control_name",
        "control_domain",
        "control_owner",
        "validation_type",
        "risk_if_failed",
        "mapped_evidence_count",
        "available_evidence_count",
        "validation_status",
        "finding",
        "recommended_action",
        "evidence_ids"
    ]

    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=csv_fields)
        writer.writeheader()

        for result in results:
            row = result.copy()
            row["evidence_ids"] = ", ".join(result["evidence_ids"])
            writer.writerow({field: row.get(field, "") for field in csv_fields})

    print("[SUCCESS] Automated GRC control validation completed.")
    print(f"[INFO] Controls evaluated: {summary['total_controls']}")
    print(f"[INFO] PASS: {summary['pass_count']}")
    print(f"[INFO] PARTIAL: {summary['partial_count']}")
    print(f"[INFO] FAIL: {summary['fail_count']}")
    print(f"[INFO] Control assurance: {summary['control_assurance_percentage']}%")
    print(f"[OUTPUT] {OUTPUT_JSON}")
    print(f"[OUTPUT] {OUTPUT_CSV}")
    print(f"[OUTPUT] {OUTPUT_SUMMARY}")


if __name__ == "__main__":
    main()

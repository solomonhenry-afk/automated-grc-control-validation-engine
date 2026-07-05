#!/usr/bin/env python3
"""
Lighthouse Technology — Evidence Integrity Validation
Domain 4 / Task 2 / Phase F
"""

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
EVIDENCE_FILE = BASE_DIR / "evidence" / "evidence_inventory.json"
OUTPUT_DIR = BASE_DIR / "output"

INTEGRITY_JSON = OUTPUT_DIR / "evidence_integrity_report.json"
INTEGRITY_CSV = OUTPUT_DIR / "evidence_integrity_report.csv"
INTEGRITY_SUMMARY = OUTPUT_DIR / "evidence_integrity_summary.json"


def sha256_file(path: Path) -> str:
    """Return the SHA-256 hash of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not EVIDENCE_FILE.exists():
        raise FileNotFoundError(f"Evidence inventory not found: {EVIDENCE_FILE}")

    inventory = load_json(EVIDENCE_FILE)
    evidence_items = inventory.get("evidence_items", [])

    generated_artifacts = [
        "output/control_validation_results.json",
        "output/control_validation_results.csv",
        "output/control_validation_summary.json",
        "output/control_drift_report.json",
        "output/control_drift_report.csv",
        "output/control_drift_summary.json",
        "output/control_risk_register.json",
        "output/control_risk_register.csv",
        "output/remediation_workflow.json",
        "output/remediation_workflow.csv",
        "output/risk_remediation_summary.json"
    ]

    records = []

    for item in evidence_items:
        records.append({
            "integrity_id": f"INT-{item['evidence_id']}",
            "record_type": "SOURCE_EVIDENCE",
            "reference_id": item["evidence_id"],
            "title": item["title"],
            "artifact_reference": item["artifact_reference"],
            "availability_status": item["status"].upper(),
            "integrity_status": (
                "TRACEABLE"
                if item["status"].lower() == "available"
                else "UNAVAILABLE"
            ),
            "sha256": "NOT_APPLICABLE",
            "validation_note": (
                "Evidence is mapped to a control and available for governance review."
                if item["status"].lower() == "available"
                else "Evidence is not currently available for validation."
            )
        })

    for relative_path in generated_artifacts:
        artifact_path = BASE_DIR / relative_path
        exists = artifact_path.exists()

        records.append({
            "integrity_id": f"INT-GEN-{artifact_path.stem.upper()}",
            "record_type": "GENERATED_ARTIFACT",
            "reference_id": relative_path,
            "title": artifact_path.name,
            "artifact_reference": relative_path,
            "availability_status": "AVAILABLE" if exists else "MISSING",
            "integrity_status": "VERIFIED" if exists else "MISSING",
            "sha256": sha256_file(artifact_path) if exists else "NOT_AVAILABLE",
            "validation_note": (
                "Generated governance artifact exists and has a recorded SHA-256 hash."
                if exists
                else "Required governance artifact is missing."
            )
        })

    traceable_count = sum(
        1 for record in records
        if record["integrity_status"] in {"TRACEABLE", "VERIFIED"}
    )

    missing_count = sum(
        1 for record in records
        if record["integrity_status"] in {"UNAVAILABLE", "MISSING"}
    )

    summary = {
        "report_name": "Lighthouse Technology Evidence Integrity Summary",
        "task": "Domain 4 Task 2 - Automated GRC Control Validation Engine",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_records_checked": len(records),
        "traceable_or_verified_records": traceable_count,
        "missing_or_unavailable_records": missing_count,
        "evidence_integrity_percentage": round(
            (traceable_count / len(records) * 100) if records else 0,
            2
        ),
        "overall_integrity_status": (
            "VERIFIED" if missing_count == 0 else "ATTENTION_REQUIRED"
        )
    }

    with INTEGRITY_JSON.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)

    with INTEGRITY_SUMMARY.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    fields = [
        "integrity_id",
        "record_type",
        "reference_id",
        "title",
        "artifact_reference",
        "availability_status",
        "integrity_status",
        "sha256",
        "validation_note"
    ]

    with INTEGRITY_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

    print("[SUCCESS] Evidence integrity validation completed.")
    print(f"[INFO] Records checked: {summary['total_records_checked']}")
    print(f"[INFO] Verified or traceable: {summary['traceable_or_verified_records']}")
    print(f"[INFO] Missing or unavailable: {summary['missing_or_unavailable_records']}")
    print(f"[INFO] Integrity status: {summary['overall_integrity_status']}")
    print(f"[OUTPUT] {INTEGRITY_JSON}")
    print(f"[OUTPUT] {INTEGRITY_CSV}")
    print(f"[OUTPUT] {INTEGRITY_SUMMARY}")


if __name__ == "__main__":
    main()

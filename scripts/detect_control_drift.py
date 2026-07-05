#!/usr/bin/env python3
"""
Lighthouse Technology — Control Drift Detection Engine
Domain 4 / Task 2 / Phase D

Compares:
  - output/baselines/control_validation_baseline.json
  - output/control_validation_results.json

Writes:
  - output/control_drift_report.json
  - output/control_drift_report.csv
  - output/control_drift_summary.json
"""

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BASELINE_FILE = BASE_DIR / "output" / "baselines" / "control_validation_baseline.json"
CURRENT_FILE = BASE_DIR / "output" / "control_validation_results.json"
OUTPUT_DIR = BASE_DIR / "output"

DRIFT_JSON = OUTPUT_DIR / "control_drift_report.json"
DRIFT_CSV = OUTPUT_DIR / "control_drift_report.csv"
DRIFT_SUMMARY = OUTPUT_DIR / "control_drift_summary.json"

STATUS_RANK = {
    "FAIL": 0,
    "PARTIAL": 1,
    "PASS": 2
}


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def classify_drift(baseline_status: str, current_status: str) -> str:
    """Classify status movement between baseline and current validation."""
    if baseline_status == current_status:
        return "NO_CHANGE"

    baseline_rank = STATUS_RANK.get(baseline_status, -1)
    current_rank = STATUS_RANK.get(current_status, -1)

    if current_rank < baseline_rank:
        return "DEGRADED"

    if current_rank > baseline_rank:
        return "IMPROVED"

    return "CHANGED"


def main():
    if not BASELINE_FILE.exists():
        raise FileNotFoundError(
            f"Baseline file not found: {BASELINE_FILE}\n"
            "Create the baseline before running drift detection."
        )

    if not CURRENT_FILE.exists():
        raise FileNotFoundError(
            f"Current validation results not found: {CURRENT_FILE}\n"
            "Run scripts/validate_controls.py first."
        )

    baseline_results = load_json(BASELINE_FILE)
    current_results = load_json(CURRENT_FILE)

    baseline_by_control = {
        record["control_id"]: record
        for record in baseline_results
    }

    current_by_control = {
        record["control_id"]: record
        for record in current_results
    }

    all_control_ids = sorted(
        set(baseline_by_control.keys()) | set(current_by_control.keys())
    )

    drift_records = []

    for control_id in all_control_ids:
        baseline = baseline_by_control.get(control_id)
        current = current_by_control.get(control_id)

        if baseline is None:
            drift_type = "NEW_CONTROL"
            baseline_status = "NOT_PRESENT"
            current_status = current["validation_status"]
            control_name = current["control_name"]
            risk_if_failed = current["risk_if_failed"]
            baseline_evidence_count = 0
            current_evidence_count = current["available_evidence_count"]

        elif current is None:
            drift_type = "REMOVED_CONTROL"
            baseline_status = baseline["validation_status"]
            current_status = "NOT_PRESENT"
            control_name = baseline["control_name"]
            risk_if_failed = baseline["risk_if_failed"]
            baseline_evidence_count = baseline["available_evidence_count"]
            current_evidence_count = 0

        else:
            baseline_status = baseline["validation_status"]
            current_status = current["validation_status"]
            drift_type = classify_drift(baseline_status, current_status)
            control_name = current["control_name"]
            risk_if_failed = current["risk_if_failed"]
            baseline_evidence_count = baseline["available_evidence_count"]
            current_evidence_count = current["available_evidence_count"]

        requires_attention = drift_type in {
            "DEGRADED",
            "REMOVED_CONTROL"
        }

        drift_records.append({
            "drift_id": f"DRIFT-{control_id}",
            "detected_at_utc": datetime.now(timezone.utc).isoformat(),
            "control_id": control_id,
            "control_name": control_name,
            "risk_if_failed": risk_if_failed,
            "baseline_status": baseline_status,
            "current_status": current_status,
            "baseline_available_evidence_count": baseline_evidence_count,
            "current_available_evidence_count": current_evidence_count,
            "drift_type": drift_type,
            "requires_attention": requires_attention,
            "recommended_action": (
                "Investigate evidence loss or control degradation and initiate remediation."
                if requires_attention
                else "Maintain periodic validation and evidence refresh."
            )
        })

    degraded_count = sum(
        1 for record in drift_records
        if record["drift_type"] == "DEGRADED"
    )

    improved_count = sum(
        1 for record in drift_records
        if record["drift_type"] == "IMPROVED"
    )

    no_change_count = sum(
        1 for record in drift_records
        if record["drift_type"] == "NO_CHANGE"
    )

    attention_count = sum(
        1 for record in drift_records
        if record["requires_attention"]
    )

    summary = {
        "report_name": "Lighthouse Technology Control Drift Detection Summary",
        "task": "Domain 4 Task 2 - Automated GRC Control Validation Engine",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "baseline_file": str(BASELINE_FILE.relative_to(BASE_DIR)),
        "current_file": str(CURRENT_FILE.relative_to(BASE_DIR)),
        "controls_compared": len(drift_records),
        "degraded_controls": degraded_count,
        "improved_controls": improved_count,
        "unchanged_controls": no_change_count,
        "controls_requiring_attention": attention_count,
        "overall_drift_status": (
            "ATTENTION_REQUIRED"
            if attention_count > 0
            else "STABLE"
        )
    }

    with DRIFT_JSON.open("w", encoding="utf-8") as file:
        json.dump(drift_records, file, indent=2)

    with DRIFT_SUMMARY.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    csv_fields = [
        "drift_id",
        "detected_at_utc",
        "control_id",
        "control_name",
        "risk_if_failed",
        "baseline_status",
        "current_status",
        "baseline_available_evidence_count",
        "current_available_evidence_count",
        "drift_type",
        "requires_attention",
        "recommended_action"
    ]

    with DRIFT_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=csv_fields)
        writer.writeheader()
        writer.writerows(drift_records)

    print("[SUCCESS] Control drift detection completed.")
    print(f"[INFO] Controls compared: {summary['controls_compared']}")
    print(f"[INFO] Degraded controls: {summary['degraded_controls']}")
    print(f"[INFO] Improved controls: {summary['improved_controls']}")
    print(f"[INFO] Unchanged controls: {summary['unchanged_controls']}")
    print(f"[INFO] Overall drift status: {summary['overall_drift_status']}")
    print(f"[OUTPUT] {DRIFT_JSON}")
    print(f"[OUTPUT] {DRIFT_CSV}")
    print(f"[OUTPUT] {DRIFT_SUMMARY}")


if __name__ == "__main__":
    main()

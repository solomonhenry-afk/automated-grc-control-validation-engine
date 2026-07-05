#!/usr/bin/env python3
"""
Lighthouse Technology — Risk Correlation and Remediation Workflow
Domain 4 / Task 2 / Phase E

Reads:
  - output/control_validation_results.json
  - output/control_drift_report.json

Writes:
  - output/control_risk_register.json
  - output/control_risk_register.csv
  - output/remediation_workflow.json
  - output/remediation_workflow.csv
  - output/risk_remediation_summary.json
"""

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

VALIDATION_FILE = OUTPUT_DIR / "control_validation_results.json"
DRIFT_FILE = OUTPUT_DIR / "control_drift_report.json"

RISK_JSON = OUTPUT_DIR / "control_risk_register.json"
RISK_CSV = OUTPUT_DIR / "control_risk_register.csv"
REMEDIATION_JSON = OUTPUT_DIR / "remediation_workflow.json"
REMEDIATION_CSV = OUTPUT_DIR / "remediation_workflow.csv"
SUMMARY_JSON = OUTPUT_DIR / "risk_remediation_summary.json"

RISK_SCORE_MAP = {
    "Low": 2,
    "Medium": 5,
    "High": 8,
    "Critical": 10
}

STATUS_LIKELIHOOD_MAP = {
    "PASS": 1,
    "PARTIAL": 3,
    "FAIL": 5
}


def load_json(path: Path):
    """Load a JSON file."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def determine_priority(residual_risk_score: int) -> str:
    """Assign a remediation priority from the residual risk score."""
    if residual_risk_score >= 40:
        return "CRITICAL"
    if residual_risk_score >= 24:
        return "HIGH"
    if residual_risk_score >= 10:
        return "MEDIUM"
    return "LOW"


def determine_due_window(priority: str) -> str:
    """Set a governance remediation target window."""
    windows = {
        "CRITICAL": "Immediate - within 24 hours",
        "HIGH": "Within 7 days",
        "MEDIUM": "Within 30 days",
        "LOW": "Within 90 days"
    }
    return windows[priority]


def main():
    """Generate risk and remediation outputs."""
    if not VALIDATION_FILE.exists():
        raise FileNotFoundError(
            f"Missing validation results: {VALIDATION_FILE}\n"
            "Run scripts/validate_controls.py first."
        )

    if not DRIFT_FILE.exists():
        raise FileNotFoundError(
            f"Missing drift report: {DRIFT_FILE}\n"
            "Run scripts/detect_control_drift.py first."
        )

    validation_results = load_json(VALIDATION_FILE)
    drift_results = load_json(DRIFT_FILE)

    drift_by_control = {
        item["control_id"]: item
        for item in drift_results
    }

    risk_register = []
    remediation_workflow = []

    for validation in validation_results:
        control_id = validation["control_id"]
        control_status = validation["validation_status"]
        drift = drift_by_control.get(control_id, {})
        drift_type = drift.get("drift_type", "NO_CHANGE")

        impact = RISK_SCORE_MAP.get(validation["risk_if_failed"], 5)
        likelihood = STATUS_LIKELIHOOD_MAP.get(control_status, 3)

        if drift_type in {"DEGRADED", "REMOVED_CONTROL"}:
            likelihood = min(likelihood + 1, 5)

        inherent_risk_score = impact * likelihood

        control_effectiveness = {
            "PASS": 0.80,
            "PARTIAL": 0.45,
            "FAIL": 0.10
        }.get(control_status, 0.30)

        residual_risk_score = round(
            inherent_risk_score * (1 - control_effectiveness),
            2
        )

        priority = determine_priority(residual_risk_score)

        risk_record = {
            "risk_id": f"RISK-{control_id}",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "control_id": control_id,
            "control_name": validation["control_name"],
            "control_owner": validation["control_owner"],
            "control_status": control_status,
            "drift_type": drift_type,
            "risk_if_failed": validation["risk_if_failed"],
            "impact_score": impact,
            "likelihood_score": likelihood,
            "inherent_risk_score": inherent_risk_score,
            "control_effectiveness": control_effectiveness,
            "residual_risk_score": residual_risk_score,
            "residual_risk_priority": priority,
            "evidence_ids": validation["evidence_ids"],
            "risk_statement": (
                f"If {validation['control_name']} is ineffective or lacks sufficient "
                f"evidence, Lighthouse Technology may experience increased exposure "
                f"to {validation['risk_if_failed'].lower()}."
            )
        }

        risk_register.append(risk_record)

        if control_status != "PASS" or drift_type in {"DEGRADED", "REMOVED_CONTROL"}:
            remediation_workflow.append({
                "remediation_id": f"REM-{control_id}",
                "created_at_utc": datetime.now(timezone.utc).isoformat(),
                "risk_id": risk_record["risk_id"],
                "control_id": control_id,
                "control_name": validation["control_name"],
                "assigned_owner": validation["control_owner"],
                "priority": priority,
                "due_window": determine_due_window(priority),
                "status": "OPEN",
                "trigger": (
                    f"Control status: {control_status}; "
                    f"drift status: {drift_type}"
                ),
                "recommended_action": validation["recommended_action"],
                "validation_required": (
                    "Re-run automated control validation and drift detection "
                    "after remediation evidence is collected."
                )
            })

    priority_counts = {
        priority: sum(
            1 for risk in risk_register
            if risk["residual_risk_priority"] == priority
        )
        for priority in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    }

    summary = {
        "report_name": "Lighthouse Technology Risk Correlation and Remediation Summary",
        "task": "Domain 4 Task 2 - Automated GRC Control Validation Engine",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_risk_records": len(risk_register),
        "open_remediation_actions": len(remediation_workflow),
        "risk_priority_distribution": priority_counts,
        "highest_residual_risk_score": max(
            (risk["residual_risk_score"] for risk in risk_register),
            default=0
        ),
        "governance_status": (
            "REMEDIATION_REQUIRED"
            if remediation_workflow
            else "CONTROL_POSTURE_STABLE"
        )
    }

    with RISK_JSON.open("w", encoding="utf-8") as file:
        json.dump(risk_register, file, indent=2)

    with REMEDIATION_JSON.open("w", encoding="utf-8") as file:
        json.dump(remediation_workflow, file, indent=2)

    with SUMMARY_JSON.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)

    risk_fields = [
        "risk_id",
        "control_id",
        "control_name",
        "control_owner",
        "control_status",
        "drift_type",
        "risk_if_failed",
        "impact_score",
        "likelihood_score",
        "inherent_risk_score",
        "control_effectiveness",
        "residual_risk_score",
        "residual_risk_priority",
        "risk_statement"
    ]

    with RISK_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=risk_fields)
        writer.writeheader()

        for risk in risk_register:
            writer.writerow({
                field: risk.get(field, "")
                for field in risk_fields
            })

    remediation_fields = [
        "remediation_id",
        "risk_id",
        "control_id",
        "control_name",
        "assigned_owner",
        "priority",
        "due_window",
        "status",
        "trigger",
        "recommended_action",
        "validation_required"
    ]

    with REMEDIATION_CSV.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=remediation_fields)
        writer.writeheader()

        for remediation in remediation_workflow:
            writer.writerow({
                field: remediation.get(field, "")
                for field in remediation_fields
            })

    print("[SUCCESS] Risk correlation and remediation workflow completed.")
    print(f"[INFO] Risk records generated: {summary['total_risk_records']}")
    print(f"[INFO] Open remediation actions: {summary['open_remediation_actions']}")
    print(f"[INFO] Governance status: {summary['governance_status']}")
    print(f"[OUTPUT] {RISK_JSON}")
    print(f"[OUTPUT] {RISK_CSV}")
    print(f"[OUTPUT] {REMEDIATION_JSON}")
    print(f"[OUTPUT] {REMEDIATION_CSV}")
    print(f"[OUTPUT] {SUMMARY_JSON}")


if __name__ == "__main__":
    main()

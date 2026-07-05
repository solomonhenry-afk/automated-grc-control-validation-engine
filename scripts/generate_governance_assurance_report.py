#!/usr/bin/env python3
"""
Lighthouse Technology — Governance Assurance Report Generator
Domain 4 / Task 2 / Phase F
"""

import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
REPORTS_DIR = BASE_DIR / "reports"

VALIDATION_SUMMARY = OUTPUT_DIR / "control_validation_summary.json"
DRIFT_SUMMARY = OUTPUT_DIR / "control_drift_summary.json"
RISK_SUMMARY = OUTPUT_DIR / "risk_remediation_summary.json"
INTEGRITY_SUMMARY = OUTPUT_DIR / "evidence_integrity_summary.json"

REPORT_FILE = REPORTS_DIR / "task2_governance_assurance_report.md"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    required_files = [
        VALIDATION_SUMMARY,
        DRIFT_SUMMARY,
        RISK_SUMMARY,
        INTEGRITY_SUMMARY
    ]

    missing_files = [str(path) for path in required_files if not path.exists()]
    if missing_files:
        raise FileNotFoundError(
            "Missing required input files:\n- " + "\n- ".join(missing_files)
        )

    validation = load_json(VALIDATION_SUMMARY)
    drift = load_json(DRIFT_SUMMARY)
    risk = load_json(RISK_SUMMARY)
    integrity = load_json(INTEGRITY_SUMMARY)

    report = f"""# Lighthouse Technology Governance Assurance Report

## Domain 4 — Enterprise GRC Intelligence, Risk Analytics & Cyber Resilience Engineering
### Task 2 — Automated GRC Control Validation Engine

**Generated:** {datetime.now(timezone.utc).isoformat()}

---

## Executive Summary

Task 2 operationalizes evidence-based control assurance by connecting the enterprise control catalog, evidence inventory, automated validation results, drift detection, risk correlation, remediation workflow, and evidence-integrity verification.

The current governance posture is **{risk["governance_status"]}**.

---

## Control Assurance

| Metric | Result |
|---|---:|
| Total controls evaluated | {validation["total_controls"]} |
| PASS | {validation["pass_count"]} |
| PARTIAL | {validation["partial_count"]} |
| FAIL | {validation["fail_count"]} |
| Control assurance percentage | {validation["control_assurance_percentage"]}% |

---

## Control Drift

| Metric | Result |
|---|---:|
| Controls compared | {drift["controls_compared"]} |
| Degraded controls | {drift["degraded_controls"]} |
| Improved controls | {drift["improved_controls"]} |
| Unchanged controls | {drift["unchanged_controls"]} |
| Controls requiring attention | {drift["controls_requiring_attention"]} |
| Overall drift status | {drift["overall_drift_status"]} |

---

## Risk and Remediation

| Metric | Result |
|---|---:|
| Risk records generated | {risk["total_risk_records"]} |
| Open remediation actions | {risk["open_remediation_actions"]} |
| Highest residual risk score | {risk["highest_residual_risk_score"]} |
| Governance status | {risk["governance_status"]} |

### Risk Priority Distribution

| Priority | Count |
|---|---:|
| Critical | {risk["risk_priority_distribution"]["CRITICAL"]} |
| High | {risk["risk_priority_distribution"]["HIGH"]} |
| Medium | {risk["risk_priority_distribution"]["MEDIUM"]} |
| Low | {risk["risk_priority_distribution"]["LOW"]} |

---

## Evidence Integrity

| Metric | Result |
|---|---:|
| Records checked | {integrity["total_records_checked"]} |
| Traceable or verified records | {integrity["traceable_or_verified_records"]} |
| Missing or unavailable records | {integrity["missing_or_unavailable_records"]} |
| Evidence integrity percentage | {integrity["evidence_integrity_percentage"]}% |
| Overall integrity status | {integrity["overall_integrity_status"]} |

---

## Governance Conclusion

The Task 2 control-validation workflow demonstrates how enterprise technical evidence can be converted into repeatable governance assurance. The current result reflects the available evidence inventory and generated validation artifacts at the time of execution.

Future validation cycles should compare against the established baseline, investigate degraded controls, create remediation actions where needed, and retain refreshed evidence for auditability.

---

## Generated Governance Artifacts

- `output/control_validation_results.json`
- `output/control_drift_report.json`
- `output/control_risk_register.json`
- `output/remediation_workflow.json`
- `output/evidence_integrity_report.json`
- `reports/task2_governance_assurance_report.md`
"""

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write(report)

    print("[SUCCESS] Governance assurance report generated.")
    print(f"[OUTPUT] {REPORT_FILE}")


if __name__ == "__main__":
    main()

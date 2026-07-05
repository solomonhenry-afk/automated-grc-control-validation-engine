# Task 2 Screenshot Checklist

## Phase A — Control Catalog and Validation Scope
- Control catalog opened in nano or displayed with `cat`
- Control IDs, owners, framework mappings, and validation types visible

## Phase B — Evidence Intake and Source Mapping
- Successful JSON validation of `evidence/evidence_inventory.json`
- Evidence inventory showing mapped Domain 1–4 artifacts

## Phase C — Automated Control Test Development
- `python3 scripts/validate_controls.py` successful execution
- `control_validation_summary.json` output
- CSV control validation report displayed in the terminal

## Phase D — Control Execution and Drift Detection
- Baseline files visible in `output/baselines/`
- `python3 scripts/detect_control_drift.py` successful execution
- Drift summary showing the initial stable baseline

## Phase E — Risk Correlation and Remediation Workflow
- `python3 scripts/generate_risk_remediation_workflow.py` successful execution
- Risk remediation summary
- Risk register CSV displayed in the terminal

## Phase F — Governance Reporting and Evidence Integrity
- `python3 scripts/validate_evidence_integrity.py` successful execution
- `python3 scripts/generate_governance_assurance_report.py` successful execution
- Evidence integrity summary
- Governance assurance report displayed in the terminal

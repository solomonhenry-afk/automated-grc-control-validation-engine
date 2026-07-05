# Phase E — Risk Correlation and Remediation Workflow

## Objective

Translate automated control-validation and drift-detection outputs into structured risk records and remediation actions.

## Risk Correlation Inputs

- `output/control_validation_results.json`
- `output/control_drift_report.json`

## Risk Scoring Logic

The workflow calculates:

- **Impact score** from the control's risk-if-failed classification
- **Likelihood score** from the control validation result
- **Drift adjustment** when a control has degraded or been removed
- **Control effectiveness** from PASS, PARTIAL, or FAIL status
- **Residual risk score** after accounting for control effectiveness
- **Remediation priority** and target response window

## Remediation Trigger Conditions

A remediation workflow record is created when:

- A control has a `PARTIAL` validation status
- A control has a `FAIL` validation status
- A control has degraded from its baseline
- A control has been removed from current validation coverage

## Outputs

- `output/control_risk_register.json`
- `output/control_risk_register.csv`
- `output/remediation_workflow.json`
- `output/remediation_workflow.csv`
- `output/risk_remediation_summary.json`

## Current Result

The current baseline produces five risk records and zero remediation actions. This indicates that the validated controls remain stable and that no evidence-driven remediation action is presently required.

## Governance Value

This workflow prevents control-validation findings from remaining isolated technical results. It converts them into owned, prioritized, and measurable governance actions that can be revalidated after remediation.

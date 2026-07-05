# Phase D — Control Execution and Drift Detection

## Objective

Execute the automated control validation engine, preserve an approved baseline, and detect changes in control assurance status over time.

## Baseline Model

The first successful validation output is stored as the Task 2 baseline:

- `output/baselines/control_validation_baseline.json`
- `output/baselines/control_validation_baseline_summary.json`

Future validation results are compared against this baseline to identify governance-relevant change.

## Drift Categories

| Drift Type | Meaning | Governance Response |
|---|---|---|
| NO_CHANGE | Control status remains unchanged | Continue scheduled validation |
| IMPROVED | Control status increased, such as PARTIAL to PASS | Record improvement and retain evidence |
| DEGRADED | Control status decreased, such as PASS to PARTIAL or FAIL | Investigate and initiate remediation |
| NEW_CONTROL | A control exists in the current run but not the baseline | Review, approve, and baseline the control |
| REMOVED_CONTROL | A baseline control is absent from the current run | Investigate possible governance coverage loss |

## Outputs

- `output/control_drift_report.json`
- `output/control_drift_report.csv`
- `output/control_drift_summary.json`

## Current Baseline Result

The initial comparison should show a stable posture because the current validation results match the approved baseline. This confirms that the drift-detection engine is operational and ready to identify future evidence loss, control degradation, or assurance improvements.

## Governance Value

Drift detection provides continuous assurance by identifying when the control-evidence posture changes. It creates a measurable trigger for remediation, risk reassessment, evidence refresh, and executive reporting.

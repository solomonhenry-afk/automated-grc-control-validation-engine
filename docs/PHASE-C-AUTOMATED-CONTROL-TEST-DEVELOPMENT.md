# Phase C — Automated Control Test Development

## Objective

Develop a reusable Python-based control validation engine that evaluates the availability and traceability of evidence mapped to Lighthouse Technology enterprise security controls.

## Validation Engine Inputs

- `controls/control_catalog.json`
- `evidence/evidence_inventory.json`

## Validation Logic

The engine evaluates each control based on the number of mapped evidence artifacts marked as available.

| Status | Logic |
|---|---|
| PASS | Two or more available evidence items are mapped to the control |
| PARTIAL | One available evidence item is mapped to the control |
| FAIL | No available evidence items are mapped to the control |

## Generated Outputs

| Output | Purpose |
|---|---|
| `output/control_validation_results.json` | Structured validation records with evidence and framework mappings |
| `output/control_validation_results.csv` | Spreadsheet-ready control validation report |
| `output/control_validation_summary.json` | Aggregated assurance metrics and validation status totals |

## Governance Value

The engine converts evidence availability into repeatable control assurance results. It provides a baseline for future control-drift detection, remediation prioritization, evidence quality checks, and executive governance reporting.

## Current Limitation

This phase validates evidence presence and traceability. Future phases will add control drift comparison, risk correlation, remediation workflows, integrity validation, and executive reporting.

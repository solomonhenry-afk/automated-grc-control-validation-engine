# Phase A — Control Catalog and Validation Scope

## Objective

Define a machine-readable enterprise control catalog that converts existing Lighthouse Technology evidence from Domains 1–3 into testable governance controls.

## Control Domains

- Identity and Access Management
- Network Segmentation and Trust Boundaries
- IDS/IPS Detection Coverage
- Security Logging and Telemetry Coverage
- Remediation Effectiveness

## Validation Approach

Each control includes:

- A unique control identifier
- A governance objective
- Evidence sources
- Validation type
- Validation logic
- Framework mappings
- Control owner
- Risk classification if the control fails

## Validation Types

| Type | Meaning |
|---|---|
| Automated | The engine directly checks required artifacts, records, fields, or output files |
| Evidence-based | The engine checks that required evidence artifacts are present and traceable |
| Hybrid | The engine combines automated checks with evidence review requirements |

## Scope

This task validates the presence, traceability, and governance readiness of control evidence. It does not replace live production control monitoring. Live infrastructure checks can be added later as connectors for Active Directory, Splunk, pfSense, Suricata, and cloud environments.

## Output

- `controls/control_catalog.json`
- A reusable foundation for automated control testing and compliance drift detection

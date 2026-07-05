# Phase B — Evidence Intake and Source Mapping

## Objective

Create a centralized evidence inventory that maps existing Lighthouse Technology artifacts to the enterprise controls defined in Phase A.

## Evidence Sources

The evidence inventory incorporates artifacts from Domains 1–3 and Task 1 of Domain 4:

- Active Directory privileged-group validation
- Splunk authentication and privileged-activity investigations
- VLAN architecture and segmentation documentation
- Trust-boundary validation outputs
- East-west traffic analysis
- Suricata IDS/IPS deployment evidence
- Suricata-Splunk automation outputs
- Telemetry normalization and governance outputs
- Enterprise remediation matrices
- Firewall policy engineering artifacts

## Evidence Mapping Model

Each evidence record contains:

- Evidence ID
- Related control ID
- Source domain and task
- Evidence type
- Artifact reference
- Collection method
- Availability status
- Governance value

## Evidence Intake Principle

Evidence is treated as a traceable governance object rather than an isolated screenshot or report. Each artifact must support a defined control objective and be available for validation, reporting, and future audit review.

## Output

- `evidence/evidence_inventory.json`
- Evidence-to-control traceability foundation for automated validation

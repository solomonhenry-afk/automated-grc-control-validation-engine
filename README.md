# Automated GRC Control Validation Engine

## Domain 4 — Enterprise GRC Intelligence, Risk Analytics & Cyber Resilience Engineering

### Lighthouse Technology

> **Turning enterprise security evidence into continuous control assurance, measurable risk intelligence, and remediation-ready governance decisions.**

---

## Project Overview

The **Automated GRC Control Validation Engine** operationalizes governance assurance using evidence generated across the Lighthouse Technology enterprise security environment.

Rather than relying on manually assembled compliance artifacts, this project connects security controls to traceable technical evidence from identity governance, network segmentation, intrusion detection, SIEM investigations, telemetry engineering, firewall policy engineering, and remediation operations.

The engine validates evidence coverage, establishes a control-assurance baseline, detects control drift, correlates validation outcomes to risk, generates remediation workflows, validates evidence integrity, and produces an executive-ready governance assurance report.

---

## Business Problem

Traditional governance, risk, and compliance programs often depend on periodic manual reviews, static spreadsheets, and evidence that becomes outdated quickly.

This project addresses that limitation by answering operational governance questions with structured evidence:

- Are enterprise controls supported by traceable technical evidence?
- Has control assurance changed since the approved baseline?
- Which control gaps create measurable residual risk?
- Which remediation actions require ownership and prioritization?
- Can governance reporting be generated from validated artifacts rather than unsupported claims?

---

## Architecture

```text
Enterprise Security Evidence
        │
        ▼
Control Catalog ─────► Evidence Inventory
        │                    │
        └────────────┬───────┘
                     ▼
      Automated Control Validation Engine
                     │
                     ▼
        Baseline and Drift Detection
                     │
                     ▼
      Risk Correlation and Remediation Workflow
                     │
                     ▼
       Evidence Integrity and Governance Reporting
                     │
                     ▼
        Executive Assurance and Resilience Insight
```

---

## Project Phases

| Phase | Component | Outcome |
|---|---|---|
| A | Control Catalog and Validation Scope | Enterprise control objectives, owners, mappings, and validation requirements |
| B | Evidence Intake and Source Mapping | Traceable evidence inventory from Domains 1–4 |
| C | Automated Control Test Development | Python-based evidence and control validation engine |
| D | Control Execution and Drift Detection | Baseline preservation and assurance-change detection |
| E | Risk Correlation and Remediation Workflow | Risk register and remediation queue generation |
| F | Governance Reporting and Evidence Integrity | SHA-256 artifact validation and executive assurance reporting |
| G | Documentation and Portfolio Packaging | Screenshots, GitHub documentation, and LinkedIn publication |

---

## Control Domains

| Control ID | Control Domain | Governance Objective |
|---|---|---|
| LT-IAM-001 | Identity and Access Management | Validate privileged-access visibility and identity governance evidence |
| LT-NET-001 | Network Security | Validate segmentation, trust boundaries, and internal traffic control evidence |
| LT-DET-001 | Detection Engineering | Validate IDS/IPS and SIEM detection coverage evidence |
| LT-LOG-001 | Logging and Monitoring | Validate centralized telemetry and investigation evidence |
| LT-REM-001 | Remediation Governance | Validate remediation ownership, tracking, and risk-treatment evidence |

---

## Evidence Sources

The evidence inventory maps artifacts from previous Lighthouse Technology engineering work:

- Active Directory privileged-group validation
- Splunk authentication and privileged-activity investigations
- VLAN architecture and segmentation validation
- Enterprise trust-boundary testing
- East-west traffic analysis
- Suricata IDS/IPS deployment and alerting
- Suricata-Splunk automation pipeline outputs
- Enterprise risk telemetry engineering outputs
- Firewall policy engineering artifacts
- Enterprise remediation matrices

---

## Validation Logic

| Validation Status | Evidence Condition |
|---|---|
| PASS | Two or more available evidence items are mapped to a control |
| PARTIAL | One available evidence item is mapped to a control |
| FAIL | No available evidence items are mapped to a control |

This model provides an initial assurance baseline. Future enhancements can validate live control configuration, telemetry freshness, evidence age, and policy compliance.

---

## Risk and Remediation Model

The workflow calculates:

- Impact score
- Likelihood score
- Inherent risk score
- Control effectiveness
- Residual risk score
- Remediation priority
- Governance response window

Remediation records are created when a control is partial, failed, degraded, or removed from validation coverage.

---

## Evidence Integrity

The integrity workflow verifies:

- Evidence is mapped to a control
- Availability status is recorded
- Required generated artifacts exist
- Generated artifacts receive SHA-256 hashes
- Missing artifacts are reported as governance exceptions

---

## Repository Structure

```text
Task-2-Automated-GRC-Control-Validation-Engine/
├── controls/
│   └── control_catalog.json
├── evidence/
│   └── evidence_inventory.json
├── output/
│   ├── baselines/
│   ├── control_validation_results.json
│   ├── control_drift_report.json
│   ├── control_risk_register.json
│   ├── remediation_workflow.json
│   └── evidence_integrity_report.json
├── reports/
│   └── task2_governance_assurance_report.md
├── scripts/
│   ├── validate_controls.py
│   ├── detect_control_drift.py
│   ├── generate_risk_remediation_workflow.py
│   ├── validate_evidence_integrity.py
│   └── generate_governance_assurance_report.py
├── docs/
│   ├── PHASE-A-CONTROL-CATALOG-AND-VALIDATION-SCOPE.md
│   ├── PHASE-B-EVIDENCE-INTAKE-AND-SOURCE-MAPPING.md
│   ├── PHASE-C-AUTOMATED-CONTROL-TEST-DEVELOPMENT.md
│   ├── PHASE-D-CONTROL-EXECUTION-AND-DRIFT-DETECTION.md
│   ├── PHASE-E-RISK-CORRELATION-AND-REMEDIATION-WORKFLOW.md
│   ├── PHASE-F-GOVERNANCE-REPORTING-AND-EVIDENCE-INTEGRITY.md
│   └── SCREENSHOT-CHECKLIST.md
└── README.md
```

---

## Execution Order

```bash
python3 scripts/validate_controls.py
python3 scripts/detect_control_drift.py
python3 scripts/generate_risk_remediation_workflow.py
python3 scripts/validate_evidence_integrity.py
python3 scripts/generate_governance_assurance_report.py
```

---

## Key Outputs

| Artifact | Purpose |
|---|---|
| `control_validation_results.json` | Control-level validation results and mapped evidence |
| `control_drift_report.json` | Baseline comparison and control-status movement |
| `control_risk_register.json` | Residual-risk records generated from validation outcomes |
| `remediation_workflow.json` | Owned remediation actions for control gaps |
| `evidence_integrity_report.json` | Evidence traceability and artifact-hash verification |
| `task2_governance_assurance_report.md` | Executive-ready governance assurance summary |

---

## Screenshots

Add your terminal screenshots to `screenshots/` using names such as:

```text
01-control-catalog.png
02-evidence-inventory.png
03-control-validation.png
04-drift-detection.png
05-risk-remediation.png
06-evidence-integrity.png
07-governance-assurance-report.png
```

---

## Security and Governance Value

This project demonstrates that GRC can be engineered as an operational security capability rather than a static compliance exercise.

It establishes a repeatable model for:

- Continuous control assurance
- Evidence-driven governance
- Control-drift detection
- Risk-based remediation prioritization
- Integrity-protected reporting
- Executive cyber-resilience visibility

---

# 💻 Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![SHA--256](https://img.shields.io/badge/SHA--256-4B0082?style=for-the-badge)
![MITRE ATT%26CK](https://img.shields.io/badge/MITRE_ATT%26CK-CC0000?style=for-the-badge)
![NIST CSF](https://img.shields.io/badge/NIST_CSF-003366?style=for-the-badge)
![ISO 27001](https://img.shields.io/badge/ISO_27001-005A9C?style=for-the-badge)
![CIS Controls](https://img.shields.io/badge/CIS_Controls-006699?style=for-the-badge)
![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![Suricata](https://img.shields.io/badge/Suricata-EF3B2D?style=for-the-badge)
![Active Directory](https://img.shields.io/badge/Active_Directory-003366?style=for-the-badge&logo=microsoft&logoColor=white)
![pfSense](https://img.shields.io/badge/pfSense-212121?style=for-the-badge)

</div>

---

# 📊 GitHub Analytics

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=solomonhenry-afk&show_icons=true&theme=chartreuse-dark&hide_border=true"/>

<img height="170" src="https://github-readme-streak-stats.herokuapp.com/?user=solomonhenry-afk&theme=chartreuse-dark&hide_border=true"/>

</div>

<br>

<div align="center">

<img width="80%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=solomonhenry-afk&theme=github_dark"/>

</div>

---

# 📈 Repository Visitors

<div align="center">

![](https://komarev.com/ghpvc/?username=solomonhenry-afk&style=for-the-badge&color=brightgreen)

</div>

---

#  Author

## BASSEY SOLOMON HENRY

**Cybersecurity Engineer | SOC Analyst | Detection Engineer | Purple Team | GRC Intelligence | Risk Analytics | Enterprise Security**

Passionate about building enterprise-scale security laboratories that connect technical telemetry, detection engineering, identity governance, risk analytics, remediation validation, and executive cyber-resilience reporting.

---

# 🤝 Connect With Me

<div align="center">

 **LinkedIn**

https://www.linkedin.com/in/bassey-solomon-henry/

 **GitHub**

https://github.com/solomonhenry-afk/Bassey-Solomon-Henry

 **Email**

solomon_henry111@outlook.com

</div>

---

#  Personal Philosophy

> **"Governance becomes meaningful when every risk decision can be traced back to evidence, every control can be measured over time, and every remediation action can prove that resilience improved."**

### — Solomon Henry

---

<div align="center">

##  Enterprise Security Evolution

*Building modern cybersecurity expertise through enterprise attack simulation, Active Directory security, Detection Engineering, Purple Team validation, Threat Hunting, GRC intelligence, Risk Analytics, and enterprise defensive operations.*

**Enterprise Security Evolution is a multi-domain cybersecurity engineering portfolio documenting the design, execution, validation, and detection of enterprise attack simulations across Active Directory, Detection Engineering, Purple Team Operations, Cloud Security, Threat Hunting, Digital Forensics, Security Automation, Governance, Risk, and Compliance. Each domain builds on the previous one to reflect how modern enterprise security teams defend real-world environments.**

 **If you found this project valuable, consider starring the repository and following my cybersecurity journey.**

</div>

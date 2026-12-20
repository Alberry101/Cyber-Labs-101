# Identity, IAM, Endpoint & Email Security

![Status](https://img.shields.io/badge/Status-In_Progress-E3B341)
![Identity](https://img.shields.io/badge/Identity-Microsoft_Entra_ID-0078D4)
![Security](https://img.shields.io/badge/Security-Microsoft_Defender-blue)

## Overview

Cyber Labs 101 incorporates identity, endpoint
and email security capabilities to explore
the relationship between access governance,
threat detection, workload protection and
incident response.

The implementation supports the development
of an integrated security monitoring environment
aligned with defence-in-depth and Zero Trust
principles.

## Implementation Status

| Component | Status |
|---|---|
| Microsoft Entra ID | Initial Setup |
| Test User Provisioning | Initial Validation Completed |
| Microsoft 365 | Initial Setup |
| Defender for Office 365 | Trial Activated |
| Defender for Endpoint | Integration Pending Validation |
| Defender XDR | In Progress |
| SIEM Identity Telemetry | Pending Validation |
| IAM Governance | Planned - Near Term |

## Identity and Access Management

The IAM workstream explores:

- User identity lifecycle management.
- Role-Based Access Control (RBAC).
- Least-privilege access.
- Multi-Factor Authentication (MFA).
- Conditional Access policies.
- Privileged Identity Management (PIM).
- Access reviews and identity governance.
- Service principals and managed identities.
- Authentication and audit log monitoring.

Implementation is subject to licensing,
technical prerequisites and cost evaluation.

## Endpoint Security

- Endpoint onboarding and telemetry collection.
- Microsoft Defender security monitoring.
- Endpoint detection and response.
- Device investigation.
- Endpoint isolation validation.
- Windows and future Linux workload protection.

## Email Security

- Anti-phishing policies.
- Anti-spam and anti-malware controls.
- Safe Links and Safe Attachments.
- SPF, DKIM and DMARC.
- Email threat hunting.
- Message tracing and quarantine management.
- Controlled phishing simulations.

## Security Investigation Objectives

- Investigate suspicious authentication events.
- Identify unusual account activity.
- Analyse phishing and malicious email indicators.
- Correlate identity and endpoint telemetry.
- Explore containment and remediation workflows.
- Integrate relevant telemetry with Sentinel.

## Automation and Query Development

- KQL for identity and endpoint investigations.
- PowerShell for security administration.
- Microsoft Graph API for identity operations.
- Python for data processing and automation.
- Sigma for portable detection rules.

## Business Security Value

- Reduced identity-related security risk.
- Improved access governance.
- Enhanced phishing detection.
- Improved endpoint visibility.
- More effective security investigation.
- Support for least-privilege access.

## Technical Evidence

| Reference | Technical Artefact | Status |
|---|---|---|
| IAM-001 | Test User Provisioning | Initial Validation |
| IAM-002 | RBAC Configuration | Planned |
| IAM-003 | [Entra Sign-in Monitoring](kql/01-entra-signin-monitoring.kql) | Validation Pending |
| END-001 | Endpoint Onboarding | Pending Validation |
| EMAIL-001 | Email Security Configuration | In Progress |

Sanitised screenshots, configuration records,
analytical queries and investigation results
will be added as implementation progresses.

## Related Documentation

- [SOC Architecture](../01-architecture/README.md)
- [Cloud Infrastructure](../02-cloud-infrastructure/README.md)
- [Microsoft Sentinel](../04-sentinel-detection-engineering/README.md)
- [Splunk SIEM](../05-splunk-siem/README.md)

---

[← Back to Project Overview](../README.md)

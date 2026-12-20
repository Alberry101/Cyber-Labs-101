# Technical Evidence & Validation

![Evidence](https://img.shields.io/badge/Evidence-Technical_Validation-0078D4)
![Status](https://img.shields.io/badge/Status-Continuously_Updated-2EA44F)

## Overview

This evidence library documents the practical
implementation, configuration, testing and
validation of Cyber Labs 101.

Each artefact is assigned a unique reference
identifier to support traceability across
technical documentation, project milestones
and practical demonstrations.

## Technical Evidence Register

| Reference | Artefact | Evidence Status |
|---|---|---|
| ARCH-001 | [SOC Architecture Diagram](../assets/Cyber_Labs_101_SOC_Architecture.png) | Design Document Available |
| AZ-001 | [Azure Virtual Machine Deployment](screenshots/AZ-001-vm-deployment.png) | Evidence Uploaded |
| AZ-002 | Azure Monitor Agent Configuration | Pending Upload |
| NET-001 | ICMP Connectivity Validation | Pending Upload |
| NET-002 | Traceroute Analysis | Pending Upload |
| NET-003 | TCP Port Connectivity Testing | Pending Upload |
| NET-004 | Network Security Group Configuration | Pending Upload |
| WEB-001 | IIS Web Server Deployment | Pending Upload |
| SIEM-001 | Sentinel Windows Event Ingestion | Pending Upload |
| KQL-001 | [Windows Authentication Monitoring](../04-sentinel-detection-engineering/kql/01-authentication-events.kql) | Query Available - Validation Pending |
| SPL-001 | [Splunk Authentication Monitoring](../05-splunk-siem/spl/01-authentication-events.spl) | Query Available - Validation Pending |
| IAM-001 | Test User Provisioning | Pending Upload |
| IAM-003 | [Entra Sign-in Monitoring](../06-identity-endpoint-email-security/kql/01-entra-signin-monitoring.kql) | Query Available - Validation Pending |
| PY-001 | [Python Latency Analysis](../07-security-automation/python/01-network-latency-analysis.py) | Script Available - Validation Pending |
| PY-002 | Network Performance Graph | Pending Upload |

## Validation Methodology

Technical validation considers:

- Implementation objectives.
- Configuration verification.
- Testing methodology.
- Expected and observed outcomes.
- Security control effectiveness.
- Technical limitations.
- Troubleshooting and corrective actions.
- Further validation requirements.

## Evidence Classification

- Configuration evidence
- Deployment evidence
- Security telemetry
- Analytical queries
- Connectivity test results
- Data visualisations
- Investigation walkthroughs
- Engineering troubleshooting records

## Evidence Integrity and Sanitisation

Published evidence is reviewed to protect
sensitive infrastructure and account information.

Public IP addresses, subscription identifiers,
tenant identifiers, credentials, access tokens
and sensitive account details are removed.

Evidence is collected exclusively from
authorised laboratory activities.

Planned or unvalidated capabilities are
clearly distinguished from verified results.

## Related Documentation

- [SOC Architecture](../01-architecture/README.md)
- [Cloud Infrastructure](../02-cloud-infrastructure/README.md)
- [Network Security](../03-network-security/README.md)
- [Sentinel](../04-sentinel-detection-engineering/README.md)
- [Splunk](../05-splunk-siem/README.md)
- [Identity and Endpoint Security](../06-identity-endpoint-email-security/README.md)
- [Security Automation](../07-security-automation/README.md)

---

[← Back to Project Overview](../README.md)

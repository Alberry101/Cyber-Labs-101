# Microsoft Sentinel & Detection Engineering

![Status](https://img.shields.io/badge/Status-Active_Development-2EA44F)
![SIEM](https://img.shields.io/badge/SIEM-Microsoft_Sentinel-0078D4)
![Language](https://img.shields.io/badge/Language-KQL-orange)

## Overview

Microsoft Sentinel serves as the primary SIEM
platform within Cyber Labs 101, supporting
centralised security monitoring, threat detection,
investigation and incident response.

The implementation explores the complete security
telemetry lifecycle, from data collection and
ingestion to analytical queries, detection logic
and operational security outcomes.

## Implementation Components

| Component | Status |
|---|---|
| Microsoft Sentinel | Deployed |
| Log Analytics Workspace | Deployed |
| Azure Monitor Agent | Installed |
| Windows Security Events | Initial validation completed |
| IIS Telemetry | In progress |
| Detection Engineering | In progress |
| Threat Hunting | In progress |
| Automated Incident Response | Planned |

## Security Telemetry

The laboratory explores the collection and
analysis of security telemetry from:

- Windows Server security events.
- IIS web server logs.
- Azure Activity logs.
- Microsoft Entra ID.
- Microsoft Defender XDR.
- Microsoft 365.
- Future Linux and network data sources.

## Authentication Event Analysis

| Event ID | Description | Security Relevance |
|---|---|---|
| 4624 | Successful logon | Authentication activity |
| 4625 | Failed logon | Potential suspicious authentication |

Initial analysis focuses on identifying
authentication patterns, reviewing failed logons
and developing contextual understanding of
potential account compromise.

## Detection Engineering Objectives

- Identify suspicious authentication patterns.
- Investigate repeated failed logons.
- Analyse unusual account activity.
- Develop reusable KQL queries.
- Map detection scenarios to MITRE ATT&CK.
- Evaluate false positives and detection quality.
- Develop and validate custom analytics rules.

## Engineering Challenges

- Data collection rule configuration.
- Telemetry ingestion and validation.
- Data source integration.
- Query development and optimisation.
- Detection accuracy and false positives.
- Log ingestion costs and resource management.

## Skills Demonstrated

- Microsoft Sentinel deployment
- Azure Log Analytics
- Windows security event analysis
- Kusto Query Language (KQL)
- Security telemetry validation
- Threat hunting
- Detection engineering
- SOC troubleshooting

## Business Security Value

The implementation explores how centralised
security monitoring can improve visibility,
support earlier threat identification and
enable evidence-based security investigations.

## Technical Evidence

Supporting evidence will include sanitised
query results, data ingestion records,
analytics rule configurations and investigation
walkthroughs.

### KQL Query Library

| Reference | Technical Artefact | Purpose | Status |
|---|---|---|---|
| KQL-001 | [Authentication Event Monitoring](kql/01-authentication-events.kql) | Analyse successful and failed Windows logons | Validation pending |

## Related Documentation

- [SOC Architecture](../01-architecture/README.md)
- [Cloud Infrastructure](../02-cloud-infrastructure/README.md)
- [Network Security](../03-network-security/README.md)

---

[← Back to Project Overview](../README.md)

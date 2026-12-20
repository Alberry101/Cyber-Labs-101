# Splunk SIEM & SPL Analytics

![Status](https://img.shields.io/badge/Status-In_Progress-E3B341)
![SIEM](https://img.shields.io/badge/SIEM-Splunk-black)
![Language](https://img.shields.io/badge/Language-SPL-orange)

## Overview

Splunk forms part of the multi-vendor security
monitoring strategy within Cyber Labs 101.

The implementation explores data ingestion,
indexing, security analytics and detection
engineering alongside Microsoft Sentinel,
providing a practical environment for comparing
different SIEM architectures and capabilities.

## Implementation Roadmap

| Component | Status |
|---|---|
| Splunk Cloud Integration | In Progress |
| Data Forwarding | In Progress |
| Index Configuration | Pending Validation |
| Windows Event Ingestion | Pending Validation |
| SPL Query Development | In Progress |
| Security Dashboards | Planned |
| Cross-platform Detection Validation | Planned |

## Engineering Objectives

- Establish reliable security data ingestion.
- Explore forwarder and index configuration.
- Develop reusable SPL security queries.
- Investigate Windows authentication activity.
- Compare KQL and SPL analytical approaches.
- Explore field normalisation and data models.
- Evaluate detection portability across SIEMs.
- Assess operational and ingestion costs.

## Planned Security Data Sources

- Windows security events.
- IIS web server logs.
- Cloud infrastructure telemetry.
- Linux security logs.
- Network security telemetry.
- Identity and authentication events.

## Comparative SIEM Analysis

| Capability | Microsoft Sentinel | Splunk |
|---|---|---|
| Query Language | KQL | SPL |
| Data Organisation | Log Analytics Tables | Indexes and Source Types |
| Threat Hunting | KQL Queries | SPL Searches |
| Visualisation | Workbooks | Dashboards |
| Detection | Analytics Rules | Scheduled Searches and Alerts |

## Engineering Challenges

- Data forwarding and connectivity.
- Source type identification.
- Field extraction and normalisation.
- Data ingestion validation.
- Query performance and optimisation.
- Licensing and operational cost management.

## Skills Demonstrated and Under Development

- Multi-vendor SIEM engineering
- Splunk data ingestion
- Search Processing Language (SPL)
- Security event analysis
- Detection engineering
- Threat hunting
- Cross-platform security analytics
- Technical troubleshooting

## Business Security Value

The multi-vendor approach explores how organisations
can improve security visibility, evaluate different
monitoring technologies and reduce dependency on
a single analytical platform.

## Technical Evidence

### SPL Query Library

| Reference | Technical Artefact | Status |
|---|---|---|
| SPL-001 | [Authentication Event Monitoring](spl/01-authentication-events.spl) | Validation Pending |

Supporting evidence will include sanitised
configuration records, search results, dashboards
and comparative detection analysis.

## Related Documentation

- [SOC Architecture](../01-architecture/README.md)
- [Cloud Infrastructure](../02-cloud-infrastructure/README.md)
- [Microsoft Sentinel and Detection Engineering](../04-sentinel-detection-engineering/README.md)

---

[← Back to Project Overview](../README.md)

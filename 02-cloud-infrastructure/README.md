# Azure Cloud Infrastructure

![Status](https://img.shields.io/badge/Status-Initial_Validation-2EA44F)
![Platform](https://img.shields.io/badge/Platform-Microsoft_Azure-0078D4)

## Overview

The cloud infrastructure provides the operational
foundation for Cyber Labs 101, supporting an
enterprise-inspired, multi-vendor Security
Operations Centre (SOC) within a controlled and
cost-conscious laboratory environment.

## Infrastructure Components

| Component | Purpose | Status |
|---|---|---|
| Azure Resource Group | Centralised resource management | Deployed |
| Azure Virtual Network | Network connectivity and segmentation | Configured |
| Windows Server VM | Windows security telemetry | Deployed |
| IIS Web Server VM | Web application and security monitoring | Deployed |
| Network Security Groups | Network access control | Configured |
| Log Analytics Workspace | Centralised telemetry collection | Deployed |
| Azure Monitor Agent | Security and operational data collection | Initial validation |

## Engineering Design Decisions

- Separation of internal and DMZ-style workloads.
- Granular network access controls.
- Restricted administrative access.
- Centralised security telemetry.
- Cost-conscious resource sizing.
- Scheduled virtual machine shutdown.
- Incremental integration of security capabilities.

## Technical Validation

Initial validation activities include:

- Virtual machine deployment and connectivity.
- Remote administrative access.
- ICMP connectivity testing.
- Traceroute analysis.
- TCP port connectivity testing.
- IIS web server accessibility.
- Initial Windows security event ingestion.

Further network isolation and IIS telemetry
validation remain ongoing.

## Skills Demonstrated

- Azure cloud infrastructure provisioning
- Virtual machine administration
- Cloud networking
- Security configuration
- Infrastructure troubleshooting
- Resource lifecycle management
- Cloud cost optimisation
- Technical validation and documentation

## Technical Evidence

### AZ-001 — Azure Virtual Machine Deployment

The following artefact documents the Azure
virtual machine configuration supporting
the Cyber Labs 101 infrastructure.

![AZ-001 Azure Virtual Machine Deployment](../08-technical-evidence/screenshots/AZ-001-vm-deployment.png)

*Figure 1 — Azure virtual machine deployment evidence (sanitised).*

[View Full-Size Screenshot](../08-technical-evidence/screenshots/AZ-001-vm-deployment.png) | [Technical Evidence Register](../08-technical-evidence/README.md)



## Related Documentation

- [SOC Architecture and Design](../01-architecture/README.md)

---

[← Back to Project Overview](../README.md)

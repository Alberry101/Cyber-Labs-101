# Cloud Infrastructure Deployment

## Overview

Microsoft Azure provides the foundational infrastructure for Cyber Labs 101, supporting virtualised workloads, network segmentation and centralised security monitoring.

## Deployed Infrastructure

| Resource | Purpose | Status |
|---|---|---|
| Windows Server VM | Security event generation and monitoring | Validated |
| IIS Web Server VM | Web application and DMZ-style security testing | Validated |
| Virtual Network | Workload connectivity and network segmentation | Configured |
| Network Security Groups | Granular inbound and outbound access controls | Configured |
| Log Analytics Workspace | Centralised telemetry collection | Validated |
| Azure Monitor Agent | Security telemetry collection | Initial validation |

## Implementation Approach

- Provision dedicated cloud resources.
- Establish internal and DMZ-style network segments.
- Restrict administrative access.
- Configure workload-level and subnet-level network controls.
- Establish centralised logging and monitoring.
- Apply scheduled shutdown and resource management practices.

## Validation Activities

- Successful virtual machine deployment and administrative connectivity.
- ICMP connectivity and latency testing.
- TCP port connectivity testing.
- IIS web server deployment and HTTP response validation.
- Initial Windows security event collection.

Further isolation and end-to-end telemetry validation remain ongoing.

## Engineering Challenges

Virtual machine allocation constraints, resource sizing, network access configuration and telemetry reliability have provided practical troubleshooting and engineering learning opportunities.

## Supporting Evidence

Sanitised deployment screenshots, configuration records and connectivity test results will be added following evidence review.

## Skills Demonstrated

- Azure cloud infrastructure engineering
- Virtualisation and resource management
- Network security configuration
- Infrastructure troubleshooting
- Technical validation
- Cost-conscious cloud deployment

---

[Architecture documentation](../01-architecture/README.md) | [Return to project overview](../README.md)

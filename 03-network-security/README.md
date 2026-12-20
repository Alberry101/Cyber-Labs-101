# Network Security & Segmentation

![Status](https://img.shields.io/badge/Status-Configured-0078D4)
![Domain](https://img.shields.io/badge/Domain-Network_Security-blue)

## Overview

The Cyber Labs 101 network architecture adopts
a defence-in-depth approach, combining network
segmentation, granular access controls and
host-based security mechanisms to explore
enterprise security principles.

The design aims to reduce unnecessary exposure,
restrict lateral movement and support controlled
security monitoring and investigation.

## Network Architecture

![Network Architecture](../assets/Cyber_Labs_101_SOC_Architecture.png)

## Security Controls

| Control | Purpose | Status |
|---|---|---|
| Internal Network | Separate internal workloads | Configured |
| DMZ-style Network | Separate web-facing workload | Configured |
| Subnet-level NSG | Network-level access governance | Configured |
| NIC-level NSG | Granular workload access control | Configured |
| Windows Firewall | Host-based traffic control | Further validation required |
| Restricted RDP | Controlled administrative access | Configured |
| Azure Firewall | Centralised network protection | Under evaluation |

## Engineering Design Rationale

Subnet-level network security groups provide
broader network access governance, while
NIC-level security groups enable more granular
workload-specific controls.

This layered approach supports defence in depth
and allows security policies to be evaluated
at multiple points within the infrastructure.

## Technical Validation

Network validation activities include:

- ICMP connectivity testing.
- Traceroute analysis.
- TCP port connectivity testing.
- Administrative access verification.
- IIS web server accessibility testing.
- Network security rule verification.

Further testing is required to independently
validate network isolation and effective
traffic restrictions.

## Engineering Challenges

- Maintaining secure administrative access
  with dynamically changing trusted IP addresses.
- Troubleshooting connectivity restrictions.
- Understanding effective subnet and NIC rules.
- Balancing accessibility and security.
- Evaluating additional firewall capabilities
  against operational costs.

These ongoing challenges provide practical
opportunities to develop troubleshooting,
security engineering and analytical skills.

## Business Security Value

- Reduced unnecessary service exposure.
- Improved control over administrative access.
- Support for least-privilege principles.
- Reduced potential for lateral movement.
- Enhanced visibility into network security controls.
- Cost-conscious security architecture.

## Skills Demonstrated

- Azure virtual networking
- Network segmentation
- Network Security Groups
- TCP/IP connectivity analysis
- Firewall configuration and troubleshooting
- Defence-in-depth architecture
- Security control validation
- Network performance analysis

## Future Enhancements

- Linux workload integration.
- Network telemetry integration with SIEM.
- Advanced firewall policy evaluation.
- Network isolation and lateral movement testing.
- DDoS monitoring and protection evaluation.
- Python-based network performance analytics.

## Technical Evidence

Supporting evidence will include sanitised
network configurations, connectivity test
results, effective security rules and Python
network visualisations.

## Related Documentation

- [SOC Architecture](../01-architecture/README.md)
- [Azure Cloud Infrastructure](../02-cloud-infrastructure/README.md)

---

[← Back to Project Overview](../README.md)

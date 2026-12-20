# SOC Architecture & Design

## Overview

Cyber Labs 101 explores enterprise-inspired security architecture within a controlled, cost-conscious cloud laboratory.

![SOC Architecture](../assets/Cyber_Labs_101_SOC_Architecture.png)

## Architecture Components

- Microsoft Azure cloud infrastructure
- Two Windows-based virtual machines
- Internal and DMZ-style network segments
- Subnet-level and NIC-level network security groups
- Windows Firewall
- Microsoft Sentinel and Log Analytics
- Microsoft Entra ID
- Microsoft Defender integrations
- Splunk Cloud integration (in progress)

## Design Principles

- Defence in depth
- Least privilege
- Network segmentation
- Centralised security monitoring
- Multi-vendor interoperability
- Cost optimisation

## Validation Status

Initial virtual machine connectivity and Windows security event collection have been validated.

Further network isolation testing, telemetry integration and end-to-end security validation remain ongoing.

## Future Enhancements

- Linux security monitoring
- Vulnerability management
- MISP threat intelligence
- Identity and access management
- Network security monitoring
- Security automation

---

[Return to project overview](../README.md)

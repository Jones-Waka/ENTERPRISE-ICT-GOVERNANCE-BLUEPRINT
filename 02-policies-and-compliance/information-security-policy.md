# Unified Governance & Audit Readiness Matrix (ISO 27001 / SOC 2 / TISAX / KDPA)

| Control ID | Standard Mapping | Governance Requirement | Technical & Operational Evidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| **GOV-01** | ISO A.5.15 / SOC2 CC6.1 | Logical Access & RBAC | Windows AD group audits, MFA enforcement logs, and quarterly access reviews. | Implemented |
| **GOV-02** | ISO A.7.1–A.7.4 / TISAX | Physical & Environmental Security | Biometric entry logs for server/sensitive zones, CCTV retention checks, visitor logs. | Implemented |
| **GOV-03** | ISO A.8.20 / SOC2 CC6.6 | Network Segmentation & Perimeter Defense | FortiGate VLAN firewall policies, IPS/Web Filter profiles, and quarterly rule reviews. | Implemented |
| **GOV-04** | ISO A.8.15 / SOC2 CC7.2 | Centralized Logging & Monitoring | Wazuh SIEM log ingestion (AD, FortiGate, servers) + SolarWinds/Zabbix uptime alerts. | Implemented |
| **GOV-05** | ISO A.8.13 / SOC2 A1.2 | Backup & Disaster Recovery | Daily Synology NAS + AWS S3 backup reports and signed semi-annual DR restore tests. | Implemented |
| **GOV-06** | ISO A.8.32 / SOC2 CC8.1 | Change Management | Freshdesk CAB change tickets with rollback plans and post-implementation sign-off. | Implemented |
| **GOV-07** | KDPA Sec. 25 & 41 | Data Privacy & Biometric Protection | Consent notices, encrypted biometric storage, retention schedules, and 72h ODPC runbook. | Implemented |


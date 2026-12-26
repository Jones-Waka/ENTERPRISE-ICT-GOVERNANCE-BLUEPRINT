# ENTERPRISE-ICT-GOVERNANCE-BLUEPRINT
Enterprise ICT Strategy, ISO 27001 / SOC 2 / TISAX / KDPA Governance, FortiGate Segmentation, ITIL v4 SLAs &amp; Automated KPI Reporting Blueprint
# Enterprise ICT Strategy & Governance Blueprint

> **Executive Reference Architecture** designed for a 750+ employee, multi-branch regional enterprise (**Savanna Regional Group Ltd**, Head Office + 5 Regional Branches) to deliver **99.95% infrastructure availability**, **ISO/IEC 27001, SOC 2 Type 2, TISAX & KDPA audit readiness**, and **automated operational governance**.

---

## 1. Business Context & Governance Alignment
Leading ICT across distributed branches and hybrid cloud environments requires translating business continuity, cost efficiency, and regulatory risk into standardized architectures and measurable SLAs. This repository models an end-to-end ICT operating framework aligned with:
* **ISO/IEC 27001:2022** (Information Security Management System)
* **SOC 2 Type 2** (Security, Availability, & Confidentiality Trust Services Criteria)
* **TISAX** (Information Security Assessment & Physical Access Controls)
* **Kenya Data Protection Act (KDPA, 2019)** (Personal & Biometric Data Governance)
* **ITIL v4** (Incident, Problem, Asset, & Change Management)

---

## 2. Governance Operating Model

```mermaid
flowchart TD
    A[Executive Leadership & Risk Governance] --> B[Corporate ICT & InfoSec Policies]
    B --> C1[01. Multi-Branch Roadmap & FinOps]
    B --> C2[02. ISO 27001, SOC 2, TISAX & KDPA]
    B --> C3[03. FortiGate Zero-Trust & Wazuh SIEM]
    B --> C4[04. Freshdesk ITIL v4 & JML Lifecycle]
    C1 & C2 & C3 & C4 --> D[05. Automated SLA & Audit Telemetry]
    D --> E[Monthly Executive ICT Scorecard]
    E -.->|Continuous Improvement| B
```

---

## 3. Core Executive KPIs & Operational Targets

| Domain | Metric | Target SLA / KPI | Governance & Tooling Mechanism |
| :--- | :--- | :--- | :--- |
| **Availability** | Core Branch & ERP Uptime | **≥ 99.95%** | FortiGate Dual-ISP SD-WAN + SolarWinds/Zabbix |
| **Service Desk** | P1 Critical Incident MTTR | **< 2 Hours** | Freshdesk ITSM Escalation Matrix & On-Call Rotation |
| **Identity & Access** | Leaver Access & Biometric Revocation | **< 15 Minutes** | Windows AD/Entra ID + Physical Biometric Sync |
| **Cyber Hygiene** | Critical Patch Remediation (CVSS ≥ 9.0) | **< 72 Hours** | NinjaRMM Patch Automation & Wazuh SIEM Alerts |
| **Audit & Compliance** | Firewall Rule & Physical Access Audit | **100% Quarterly** | Signed CAB Tickets, FortiGate & CCTV/Biometric Logs |
| **Cost Optimization** | ISP & SaaS OPEX Efficiency | **≥ 25% Savings** | Vendor SLA Renegotiation & License Reclamation |

---

## 4. Repository Navigation
* **[01-strategy-and-budget](./01-strategy-and-budget/)**: 3-year multi-branch ICT transformation roadmap and OPEX/CAPEX budget optimization model.
* **[02-policies-and-compliance](./02-policies-and-compliance/)**: Enforced Information Security Policy, Incident Response Plan, and unified ISO 27001 / SOC 2 / TISAX / KDPA compliance matrix.
* **[03-network-and-security-ops](./03-network-and-security-ops/)**: Branch VLAN micro-segmentation, FortiGate NGFW hardening (IPS, Web Filtering, VPN), Wazuh SIEM logging, and biometric/CCTV network isolation.
* **[04-service-delivery-and-itil](./04-service-delivery-and-itil/)**: Freshdesk ITIL priority matrix, governance RACI chart, and Joiner-Mover-Leaver (JML) asset SOP.
* **[05-governance-automation](./05-governance-automation/)**: Python compliance reporting script converting raw ITSM incident logs into an executive SLA scorecard.

---

## 5. Quickstart: Running the Governance KPI Reporter
```bash
cd 05-governance-automation
python3 compliance_kpi_reporter.py
```
*Note: All company names, IP addressing schemes, network topologies, and log datasets in this repository are synthetic reference models sanitized of any proprietary data.*

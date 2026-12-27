[![Governance Checks](https://github.com/Jones-Waka/ENTERPRISE-ICT-GOVERNANCE-BLUEPRINT/actions/workflows/governance-check.yml/badge.svg?branch=main)](https://github.com/Jones-Waka/ENTERPRISE-ICT-GOVERNANCE-BLUEPRINT/actions/workflows/governance-check.yml)

# Enterprise ICT & Information Security Governance Blueprint (ISO 27001, SOC 2, TISAX, KDPA)

> **TL;DR — Executive Reference Architecture:** An open-source ICT strategy, GRC, and security engineering blueprint designed for multi-branch enterprises (**750+ employees**, Head Office + 5 regional branches). Combines **FortiGate Zero-Trust segmentation**, **Wazuh SIEM**, **AWS hybrid security**, and **ITIL v4 service delivery** with automated Python KPI telemetry to achieve **99.95% uptime** and continuous audit readiness across **ISO/IEC 27001:2022, SOC 2 Type 2, TISAX, ISO/IEC 42001, and Kenya's Data Protection Act (KDPA, 2019)**.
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
    classDef exec fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff,font-weight:bold
    classDef policy fill:#0f766e,stroke:#2dd4bf,stroke-width:2px,color:#ffffff
    classDef domain fill:#1f2937,stroke:#9ca3af,stroke-width:1.5px,color:#f9fafb
    classDef telemetry fill:#6d28d9,stroke:#a78bfa,stroke-width:2px,color:#ffffff
    classDef outcome fill:#065f46,stroke:#34d399,stroke-width:2px,color:#ffffff,font-weight:bold

    subgraph G1["Strategy & Governance Baseline"]
        A["🏛️ Executive Leadership & Risk Committee"]:::exec
        B["📜 Corporate ICT & InfoSec Policies"]:::policy
        R["⚖️ 06. Enterprise ICT Risk Register"]:::policy
        A --> B
        A <--> R
        R -.->|Risk-Driven Controls| B
    end

    subgraph G2["Operational Execution Domains"]
        C1["📊 01. Multi-Branch Roadmap & FinOps"]:::domain
        C2["🛡️ 02. ISO 27001, SOC 2, TISAX & KDPA"]:::domain
        C3["🔒 03. FortiGate Zero-Trust & Wazuh SIEM"]:::domain
        C4["⚙️ 04. Freshdesk ITIL v4 & JML Lifecycle"]:::domain
        C5["☁️ 07. Cloud Security & AI Governance"]:::domain
    end

    subgraph G3["Assurance & Executive Reporting"]
        D["🤖 05. Automated SLA & Audit Telemetry"]:::telemetry
        E["📈 Monthly Executive ICT Scorecard"]:::outcome
        D --> E
    end

    B --> C1 & C2 & C3 & C4 & C5
    C1 & C2 & C3 & C4 & C5 --> D
    E -.->|Continuous Improvement & CAPA| A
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
* **[06-risk-management](./06-risk-management/)**: Enterprise ICT risk register mapping likelihood, impact, treatment owners, and residual risk across infrastructure and compliance domains.
* **[07-cloud-and-ai-governance](./07-cloud-and-ai-governance/)**: AWS hybrid security controls and generative AI acceptable-use governance aligned with KDPA and ISO/IEC 42001.

---

## 5. Quickstart: Running the Governance KPI Reporter
```bash
cd 05-governance-automation
python3 compliance_kpi_reporter.py
```
*Note: All company names, IP addressing schemes, network topologies, and log datasets in this repository are synthetic reference models sanitized of any proprietary data.*

---
---

## 6. Governance FAQ & Practitioner Use Cases

### How does this blueprint align FortiGate segmentation and Wazuh SIEM with ISO 27001 and TISAX?
In **[03-network-and-security-ops](./03-network-and-security-ops/)**, branch networks are isolated into dedicated VLANs (Corporate, Guest, Biometric/CCTV, and Management) enforced by **FortiGate NGFW** IPS, web filtering, and site-to-site IPsec VPN policies. All firewall events, endpoint alerts, and authentication logs stream into **Wazuh SIEM**, providing continuous monitoring and immutable audit trails required for **ISO/IEC 27001:2022 (Annex A.8)** and **TISAX physical/network security assessments**.

### How are biometric access logs and employee PII governed under Kenya's Data Protection Act (KDPA, 2019)?
**[02-policies-and-compliance](./02-policies-and-compliance/)** and **[04-service-delivery-and-itil](./04-service-delivery-and-itil/)** enforce strict data minimization, role-based access control, and a **<15-minute Joiner-Mover-Leaver (JML)** revocation SLA across Active Directory and biometric terminals. Biometric and CCTV traffic is segmented onto isolated VLANs with encrypted storage, retention schedules, and Data Protection Impact Assessment (DPIA) controls aligned with **KDPA (2019)**.

### How does this framework govern Generative AI and hybrid AWS workloads?
**[07-cloud-and-ai-governance](./07-cloud-and-ai-governance/)** establishes an **AWS hybrid security baseline** (Transit Gateway IPsec VPN, IAM Identity Center SSO, KMS customer-managed keys, and CloudTrail/GuardDuty ingestion into Wazuh SIEM) alongside an **Enterprise AI Governance Policy** aligned with **ISO/IEC 42001** and **KDPA**. It blocks unauthorized consumer AI tools at the FortiGate perimeter and prohibits restricted PII, biometric data, or client assets from entering public LLMs.

### How can IT Managers automate compliance evidence and executive SLA reporting?
**[05-governance-automation](./05-governance-automation/)** provides a Python telemetry pipeline (`compliance_kpi_reporter.py`) that ingests raw ITSM and operational logs to calculate MTTR, patch compliance, and SLA adherence automatically—replacing manual spreadsheet reporting for monthly board reviews and quarterly **SOC 2 Type 2** / **ISO 27001** audits.

### Who is this reference architecture built for?
* **IT Managers & Heads of ICT:** Standardizing multi-branch operations, ITIL v4 service delivery, FinOps cost optimization, and vendor SLAs across regional hubs.
* **Information Security & GRC Leads:** Mapping technical controls across **ISO 27001, SOC 2, TISAX, KDPA, and ISO 42001** into a unified risk register (**[06-risk-management](./06-risk-management/)**) and audit-ready policy suite.
* **Cloud & Network Security Architects:** Implementing defense-in-depth across hybrid **AWS + FortiGate** environments with centralized SIEM visibility.

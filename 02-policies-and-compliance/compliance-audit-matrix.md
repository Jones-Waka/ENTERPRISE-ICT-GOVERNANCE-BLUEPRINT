# Corporate Information Security Policy (ISP-001)

* **Owner:** ICT Manager / Infrastructure & Security Lead
* **Approval:** Executive Management / Chief Operating Officer (COO)
* **Review Cycle:** Annual or following major infrastructure/regulatory change
* **Framework Alignment:** ISO/IEC 27001:2022, SOC 2 Type 2, TISAX, Kenya Data Protection Act (2019)

---

## 1. Purpose & Scope
This policy establishes mandatory administrative, technical, and physical security controls protecting **Savanna Regional Group Ltd** systems, ERP databases, customer/employee records, and multi-branch networks. It applies to all employees, contractors, vendors, and visitors across all sites.

## 2. Identity, Access & Privilege Governance
* **Principle of Least Privilege (PoLP):** Windows Active Directory, ERP, and cloud permissions are assigned strictly via Role-Based Access Control (RBAC) security groups.
* **Multi-Factor Authentication (MFA):** MFA is mandatory for all remote access (**FortiClient VPN**), cloud consoles (**AWS/Azure**), email/collaboration suites, and administrative accounts.
* **Privileged Account Separation:** Domain Admin, Firewall Admin, and AWS Root/IAM Admin accounts must be separate from daily email/workstation accounts.
* **Physical Access & Sensitive-Area Security:** Server rooms and restricted operational floors require dual-layer **biometric access control** and continuous **enterprise CCTV** monitoring with 90-day tamper-evident retention (aligned to **TISAX** and **ISO 27001 A.7**).

## 3. Data Classification & Protection

| Classification | Examples | Storage & Transmission Standard |
| :--- | :--- | :--- |
| **Restricted** | Employee biometric templates, national IDs/KYC, financial ledgers, credentials | Encrypted at rest (**AES-256**) and in transit (**TLS 1.3**); strict RBAC & audit logging. |
| **Confidential** | Internal SOPs, network diagrams, vendor contracts, audit evidence | Stored only on approved corporate drives/Synology NAS; external sharing restricted. |
| **Internal** | Operational announcements, general IT guides | Accessible to authenticated domain users only. |
| **Public** | Approved company website content, press releases | Approved by Executive Leadership. |

## 4. Endpoint, Backup & Patch Governance
* **Endpoint Protection:** All 750+ endpoints must run centrally managed EDR/AV (**Webroot/ESET**), host firewalls, and full-disk encryption (**BitLocker**).
* **Patch SLAs:** Critical vulnerabilities (CVSS ≥ 9.0) must be remediated within **72 hours** via **NinjaRMM**; High vulnerabilities within **14 days**.
* **Immutable Backups:** Daily automated backups to local **Synology NAS** and encrypted **AWS S3** buckets, with quarterly test restores documented for audit evidence.


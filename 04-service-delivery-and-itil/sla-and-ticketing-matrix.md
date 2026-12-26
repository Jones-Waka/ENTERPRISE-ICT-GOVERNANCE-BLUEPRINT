# Freshdesk ITIL v4 SLA & Governance RACI Matrix

## 1. Incident Priority & SLA Targets

| Priority | Business Impact | Enterprise Examples | First Response | Resolution Target | Escalation Path |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P1 (Critical)** | Branch-wide outage or core ERP/network halted | Branch WAN down, Core Switch/FortiGate fault, ERP unreachable | **15 mins** | **2 hours** | L1 → Senior SysAdmin & ICT Manager immediately |
| **P2 (High)** | Department degraded or key operational workflow blocked | Floor switch port issue, FortiClient VPN outage, biometric sync down | **30 mins** | **4 hours** | L1 → L2 within 45 mins |
| **P3 (Medium)** | Single user impacted with available workaround | Secondary monitor fault, non-critical software error | **2 hours** | **1 business day** | L1 → L2 within 4 hours |
| **P4 (Low)** | Standard service request or informational query | Password reset, new peripheral request, how-to question | **4 hours** | **3 business days** | Standard Service Desk queue |

---

## 2. ICT Governance RACI Matrix
*(**R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed)*

| Governance Activity | ICT Manager | Senior SysAdmin / NetSec | IT Support / Service Desk | HR / Finance | COO |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Annual ICT Budget & Vendor SLA Negotiations | **R** | C | I | C | **A** |
| FortiGate Firewall & Core Network Changes | **A** | **R** | I | I | I |
| Major Incident (P1) Command & Post-Mortem | **A** | **R** | **R** | I | I |
| Joiner-Mover-Leaver (JML) & Biometric Access | **A** | C | **R** | **R** | I |
| ISO 27001 / SOC 2 / TISAX Audit Evidence | **R** | **R** | C | I | **A** |
| Hardware Procurement & Asset Lifecycle CMDB | **A** | C | **R** | **C** | I |


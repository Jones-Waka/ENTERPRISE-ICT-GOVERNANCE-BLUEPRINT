# Enterprise ICT Risk Assessment Methodology & Scoring Matrix (RSK-001)

* **Owner:** ICT Manager / Risk & Compliance Lead
* **Approval:** Executive Risk Committee / Chief Operating Officer (COO)
* **Review Cycle:** Semi-Annual or following major infrastructure/regulatory change
* **Framework Alignment:** ISO/IEC 27001:2022 (Clause 6.1.2 & 8.2), ISO 31000, NIST SP 800-30

---

## 1. Risk Assessment Workflow
1. **Asset & Threat Identification:** Inventory critical business assets (ERP, Active Directory, FortiGate NGFWs, AWS/Synology backups, biometric/CCTV systems) and identify credible threats and vulnerabilities.
2. **Inherent Risk Analysis:** Score each risk **before** controls using **Likelihood (1–5) × Impact (1–5)**.
3. **Control Mapping & Treatment:** Select a treatment strategy (**Mitigate**, **Transfer**, **Accept**, or **Avoid**) mapped to existing technical and administrative controls.
4. **Residual Risk Calculation:** Re-score Likelihood and Impact **after** controls to confirm residual risk falls within Executive Risk Appetite.

---

## 2. Likelihood & Impact Scoring Criteria

| Score | Likelihood Definition | Financial / Operational Impact Definition |
| :---: | :--- | :--- |
| **1 (Rare)** | May occur only in exceptional circumstances (< 5% / yr) | Negligible disruption (< 1 hr); financial loss < KES 100,000 |
| **2 (Unlikely)** | Could occur once every 2–3 years (5%–20% / yr) | Minor single-user/non-critical issue; loss KES 100,000 – 500,000 |
| **3 (Possible)** | Might occur once per year (20%–50% / yr) | Single branch degraded (< 4 hrs); loss KES 500,000 – 2,500,000 |
| **4 (Likely)** | Will probably occur multiple times per year (50%–80% / yr) | Multi-branch outage or ERP disruption; loss KES 2.5M – 10M; regulatory inquiry |
| **5 (Almost Certain)** | Expected to occur frequently without controls (> 80% / yr) | Enterprise-wide outage, ransomware, or ODPC/client data breach (> KES 10M) |

---

## 3. 5×5 Enterprise Risk Heat Map (Score = Likelihood × Impact)

| Likelihood \ Impact | 1 (Negligible) | 2 (Minor) | 3 (Moderate) | 4 (Major) | 5 (Catastrophic) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **5 (Almost Certain)** | 5 (Medium) | 10 (High) | 15 (High) | **20 (Critical)** | **25 (Critical)** |
| **4 (Likely)** | 4 (Low) | 8 (Medium) | 12 (High) | **16 (Critical)** | **20 (Critical)** |
| **3 (Possible)** | 3 (Low) | 6 (Medium) | 9 (Medium) | 12 (High) | 15 (High) |
| **2 (Unlikely)** | 2 (Low) | 4 (Low) | 6 (Medium) | 8 (Medium) | 10 (High) |
| **1 (Rare)** | 1 (Low) | 2 (Low) | 3 (Low) | 4 (Low) | 5 (Medium) |

---

## 4. Risk Appetite & Escalation Thresholds

| Rating | Score Range | Governance Action & Approval Authority |
| :--- | :---: | :--- |
| **Critical** | **16 – 25** | **Unacceptable.** Immediate containment and executive escalation (COO/CEO); mandatory remediation plan within **7 days**. |
| **High** | **10 – 15** | **Action Required.** Formal mitigation project tracked monthly by ICT Manager; risk acceptance requires **COO sign-off**. |
| **Medium** | **5 – 9** | **Managed.** Mitigated via standard SOPs, patching, and monitoring; reviewed quarterly by ICT Manager. |
| **Low** | **1 – 4** | **Acceptable.** Monitored under routine operational hygiene; no additional capital expenditure required. |

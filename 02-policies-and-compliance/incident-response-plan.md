# Enterprise Cybersecurity & Outage Incident Response Plan (IRP-002)

## 1. Severity Classification & Escalation Matrix

| Severity | Definition | Enterprise Examples | Initial Triage | Executive Escalation |
| :--- | :--- | :--- | :--- | :--- |
| **SEV-1 (Critical)** | Confirmed breach, ransomware, or full branch/ERP outage halting operations | Ransomware alert in Wazuh, HQ FortiGate failure, core ERP database down | **≤ 15 mins** | Immediate (COO, CEO, Legal, DPO) |
| **SEV-2 (High)** | Confirmed malware on single host, compromised account, or single branch WAN degradation | Phished user credentials, suspicious outbound C2 blocked by IPS, branch ISP down | **≤ 30 mins** | Within 2 hours (ICT Manager, DPO) |
| **SEV-3 (Medium)** | Blocked intrusion attempt, policy violation, or non-critical service issue | Quarantined email malware, unauthorized USB/software alert | **≤ 4 hours** | Weekly ICT governance summary |
| **SEV-4 (Low)** | False positive alert or minor configuration drift | Isolated port scan noise, informational Zabbix warning | **≤ 24 hours** | Monthly operational log |

---

## 2. Six-Phase Incident Response Lifecycle (NIST SP 800-61)
1. **Preparation:** Maintain immutable AWS/Synology backups, offline FortiGate config exports, updated network diagrams, and vendor escalation contacts.
2. **Detection & Analysis:** Correlate alerts across **Wazuh SIEM**, **FortiGate IPS**, **SolarWinds/Zabbix**, and **Webroot/ESET**; validate scope and assign an Incident Lead.
3. **Containment:** Isolate affected VLANs on FortiGate/switches, quarantine endpoints via RMM/EDR, disable compromised AD accounts, and revoke active VPN/cloud sessions.
4. **Eradication:** Purge malicious artifacts, re-image compromised endpoints from golden images, and patch exploited vulnerabilities.
5. **Recovery:** Restore verified data from clean backups, verify ERP/service integrity, and monitor closely in Wazuh for 72 hours.
6. **Post-Incident Review (PIR):** Conduct a root-cause analysis (RCA) within **5 business days**, updating firewall rules, SOPs, and staff awareness training.

---

## 3. Statutory Data Breach Notification (Kenya DPA 2019)
Where a security incident involves unauthorized access to personal or biometric data posing a risk to individuals, the Data Protection Officer (DPO) must notify the **Office of the Data Protection Commissioner (ODPC)** within **72 hours** of awareness.


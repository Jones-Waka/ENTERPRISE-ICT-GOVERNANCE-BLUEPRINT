# Multi-Branch VLAN Segmentation & Perimeter Architecture

## 1. Architectural Principles
* **Default-Deny Inter-VLAN Routing:** All inter-VLAN traffic traverses the **FortiGate NGFW** with explicit identity- and port-based security policies.
* **Branch WAN Resilience:** Each site operates dual-ISP fiber/wireless links managed via FortiGate SD-WAN health checks for automatic sub-second failover.
* **Session & NAT Capacity Governance:** FortiGate NAT IP pools and TCP session timers are engineered with a **40% headroom buffer** to prevent port exhaustion during peak branch login and ERP sync hours.

---

## 2. Standard Branch VLAN Matrix

| VLAN ID | Zone Name | Subnet (Example) | Security Policy & Isolation Rules |
| :--- | :--- | :--- | :--- |
| **VLAN 10** | `MGMT-INFRA` | `10.10.10.0/24` | FortiGate, switches, APs, Synology NAS, iLO/IPMI. Accessible **only** from IT Admin jump host via MFA. |
| **VLAN 20** | `CORP-WORKFORCE` | `10.10.20.0/23` | Staff workstations (750+ endpoints). Access to AD, ERP, M365/Google Workspace; blocked from IoT/Physical Sec. |
| **VLAN 30** | `ERP-SERVERS` | `10.10.30.0/24` | Local Windows AD Domain Controllers, ERP app/DB servers, Wazuh collectors. No direct internet egress. |
| **VLAN 40** | `VOICE-COLLAB` | `10.10.40.0/24` | IP phones and conference room systems. QoS DSCP EF priority; restricted strictly to SIP/RTP endpoints. |
| **VLAN 50** | `PHYS-SEC-IOT` | `10.10.50.0/24` | **Biometric access terminals & Enterprise CCTV**. Air-gapped from internet; communicates **only** with local NVR/attendance sync server. |
| **VLAN 99** | `GUEST-BYOD` | `172.16.99.0/24` | Visitors and personal mobile devices. Wireless client isolation enabled; routed directly to filtered internet. |

---

## 3. Perimeter & Security Hardening Controls
1. **UTM Security Profiles:** FortiGate IPS, Antivirus, DNS Filtering, and SSL Deep/Certificate Inspection enabled on outbound corporate policies.
2. **NAT Port Exhaustion Prevention:** Multi-IP dynamic NAT pools configured for high-density user VLANs alongside tuned TCP `FIN_WAIT`/`TIME_WAIT` session timers.
3. **Remote Access Governance:** **FortiClient VPN** enforces Windows AD authentication + MFA + host posture verification (active EDR/antivirus check) before granting access to `VLAN 20/30`.


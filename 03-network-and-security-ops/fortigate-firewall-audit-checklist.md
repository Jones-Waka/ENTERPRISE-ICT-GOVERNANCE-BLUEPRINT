# Quarterly FortiGate Firewall & Network Audit Checklist

* **Frequency:** Quarterly (Mandatory for ISO 27001 / SOC 2 / TISAX Audit Readiness)
* **Executor:** Senior Systems & Network Administrator
* **Approver:** ICT Manager

| Check # | Audit Control | Verification Method | Pass Criteria |
| :--- | :--- | :--- | :--- |
| **FG-01** | Change Ticket Traceability | Cross-check all active FortiGate IPv4/SD-WAN policies against Freshdesk CAB IDs. | 100% of rules reference an approved change ticket. |
| **FG-02** | Biometric & CCTV Isolation | Verify `VLAN 50 (PHYS-SEC-IOT)` has zero outbound internet rules and no corporate lateral access. | Strictly isolated to NVR and attendance sync server. |
| **FG-03** | Zero-Hit Rule Cleanup | Inspect policy hit counters over trailing 90 days. | Unused rules disabled for 30 days, then purged. |
| **FG-04** | Overly Permissive Policies | Audit rules for `Source: all`, `Destination: all`, or `Service: ALL`. | Zero unapproved `ALL` policies in production. |
| **FG-05** | Admin Management Lockdown | Check `allowaccess` settings on WAN and user VLAN interfaces. | HTTPS/SSH disabled on WAN; restricted to `VLAN 10`. |
| **FG-06** | Session Table & NAT Headroom | Review peak concurrent sessions and NAT port allocation in FortiGate & Zabbix. | Peak utilization **< 65%** of hardware session limit. |
| **FG-07** | FortiOS & FortiGuard Signatures | Verify FortiOS patch level and IPS/AV/Web Filter definition timestamps. | Supported FortiOS release; definitions < 24h old. |
| **FG-08** | Encrypted Config Backups | Validate automated FortiGate config backups to Synology NAS & AWS S3. | 100% weekly backup + quarterly test restore. |


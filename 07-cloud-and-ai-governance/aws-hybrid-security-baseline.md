# AWS Hybrid Cloud Security Baseline

## 1. Hybrid Network & Perimeter Controls
* **Site-to-Site IPsec VPN:** Dual-tunnel BGP-routed IPsec VPN (`IKEv2`, `AES-256`, `SHA-256`, `DH Group 14+`) terminating on Head Office FortiGate HA pairs and AWS Transit Gateway.
* **VPC Segmentation:** Strict separation across `Prod-ERP-VPC`, `Shared-Services-VPC`, and `Staging-VPC` using Private Subnets for compute/databases and Security Groups enforcing default-deny ingress.
* **Egress Inspection:** Outbound VPC traffic routed through centralized NAT Gateways with DNS firewall filtering and FortiGate perimeter policy parity.

## 2. Identity, Encryption & Data Residency
* **Zero Long-Lived IAM Keys:** Human access exclusively via federated SSO with mandatory phishing-resistant MFA; workloads use short-lived IAM Roles.
* **KMS Customer-Managed Keys (CMKs):** All EBS volumes, RDS databases, and S3 buckets encrypted at rest using KMS CMKs with automatic 365-day key rotation.
* **Cross-Border Transfer Controls (KDPA Sec. 48):** Production datasets containing Kenyan employee or customer PII are pinned to approved AWS regions with documented transfer safeguards and encrypted transit (`TLS 1.2+`).

## 3. Detection & Audit Telemetry (Wazuh SIEM Integration)
* **Immutable Audit Trail:** Multi-region AWS CloudTrail enabled with log file validation writing to a dedicated, Object-Lock protected S3 audit bucket.
* **Threat Detection:** Amazon GuardDuty and AWS Security Hub enabled across all accounts; high/critical findings routed via EventBridge/S3 into **Wazuh SIEM** to trigger Freshdesk P1/P2 incident tickets.
* **Quarterly Access & Security Group Review:** Automated export of IAM permissions and open Security Group rules attached to quarterly CAB compliance evidence.

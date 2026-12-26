# Endpoint & Identity Lifecycle SOP (Joiner-Mover-Leaver)

## 1. Joiner (Onboarding — Ready Day-1, 08:00)
1. **HR Trigger:** HR submits onboarding request in Freshdesk/SeamlessHR at least **48 hours** before start date.
2. **Identity & Collaboration:** Provision Windows AD account using department RBAC templates, assign Google Workspace/M365 license, and enforce MFA enrollment.
3. **Physical Access:** Enroll employee ID into **biometric access terminals** and assign authorized branch/floor zones.
4. **Endpoint Provisioning:** Deploy BitLocker-encrypted laptop enrolled in **NinjaRMM** and **Webroot/ESET**, binding asset serial number to the user in the CMDB.

## 2. Mover (Role or Branch Transfer — Target: < 4 Hours)
1. **Trigger:** HR submits Role/Branch Transfer ticket.
2. **Access Recertification:** Apply new department/branch AD security groups and biometric zone permissions while **explicitly removing** legacy privileges.
3. **CMDB Update:** Update branch location and cost center records.

## 3. Leaver (Offboarding — Target: < 15 Minutes for Terminations)
1. **Immediate Access Revocation:**
   * Disable Windows AD account and revoke all active Google Workspace/M365, ERP, and **FortiClient VPN** sessions.
   * Immediately deactivate employee profile on all **biometric access control terminals**.
   * Place mailbox/drive on legal hold or archive per HR/Department Head instruction.
2. **Asset Recovery & Sanitization:** Collect laptop, charger, and ID badge; verify physical condition; execute **NIST SP 800-88** drive wipe before re-allocation.


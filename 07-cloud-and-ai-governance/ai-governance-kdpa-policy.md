# Enterprise Generative AI & KDPA Governance Policy

## 1. Core Governance Principles
Aligned with **ISO/IEC 42001 (AI Management System)**, **ISO/IEC 27001:2022**, **TISAX**, and **Kenya's Data Protection Act (KDPA, 2019)**, all AI adoption must preserve data confidentiality, human accountability, and lawful processing.

## 2. Data Classification Rules for AI Tools
* **Restricted / Regulated Data (Strictly Prohibited in Public AI):** Employee biometric records, national IDs, payroll, customer PII, TISAX client assets, FortiGate/AWS configurations, and credentials must never be pasted into consumer or unvetted AI tools.
* **Confidential Internal Data (Enterprise Tenant Only):** Internal SOPs, anonymized financial models, and draft architecture docs may only be processed in CAB-approved enterprise AI tenants with zero-data-retention (ZDR) agreements and no model training on prompts.
* **Public Data (Approved Tools):** Open-source documentation, public regulatory text, and non-sensitive templates may be used across approved AI assistants.

## 3. Mandatory Safeguards & Enforcement
* **Shadow AI Blocking:** FortiGate Web Filtering blocks unauthorized consumer AI domains on corporate VLANs; approved enterprise AI endpoints require SSO authentication.
* **Human-in-the-Loop Verification:** Staff remain accountable for validating AI-generated code, configurations, security rules, and external communications before production deployment.
* **KDPA DPIA Gate:** Any workflow or vendor integration using AI to profile staff, process biometric/attendance logs, or automate customer decisions requires a completed Data Protection Impact Assessment (DPIA) and Data Protection Officer (DPO) sign-off prior to launch.

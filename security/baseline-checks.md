# Security Baseline & Hardening Checks

The following framework establishes a security baseline for the Aegis Platform environments. All systems must align with these standards before entering a production state.

## 1. Identity & Access Management (IAM)
- **Multi-Factor Authentication (MFA):** All administrative access (RDP, SSH, VPN) must mandate MFA (e.g., DUO, Microsoft Authenticator).
- **Principle of Least Privilege (PoLP):** Service accounts must only have access to the specific directories and binaries required for their application function. No generic `root` or `Domain Admin` execution.
- **Strong Passwords:** Minimum 16 characters, enforcing complexity (uppercase, lowercase, numbers, symbols), rotated every 90 days if not using passwordless auth.

## 2. Endpoint Configuration
- **Patching:** Systems must be integrated into the automated patching cycle (e.g., WSUS, Canonical Landscape). Critical CVEs must be patched within 48 hours of release.
- **Endpoint Protection:** All endpoints must run the corporate-approved EDR (Endpoint Detection and Response) agent (e.g., CrowdStrike, SentinelOne).

## 3. Auditing & Logging
- **Event Forwarding:** Security logs from Windows Event Viewer and Linux `/var/log/auth.log` must be forwarded to the central SIEM (Security Information and Event Management) system.
- **Log Review:** Audits of administrative logins should be performed via automated alerting, with manual spot-checks quarterly.

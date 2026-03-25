# Threat & Anomaly Detection Log

This log tracks simulated security events detected within the Aegis Platform environment. Each entry mirrors a real-world SIEM/EDR alert workflow.

---

## Threat Event 001 — Brute-Force SSH Attempt
**Date:** 2026-03-10  
**Source Machine:** `LNX-OPS01`  
**Detected Via:** `journalctl -u ssh` — repeated "Failed password" entries  
**Attacker IP (Simulated):** `185.224.137.42` (External — Eastern Europe ASN)  

**Details:**
- 47 failed login attempts for user `root` in under 2 minutes.
- Attempts sourced from a single IP (automated credential stuffing tool pattern).

**Response:**
1. Identified the IP via `auth.log`: `grep "Failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c | sort -rn`
2. Blocked the IP with UFW: `sudo ufw deny from 185.224.137.42 to any`
3. Confirmed SSH root login was disabled (`PermitRootLogin no` in `/etc/ssh/sshd_config`).
4. Logged event to Nexus ITSM (Ticket #1005 — High Priority).

**Outcome:** Attack neutralized. No successful authentication.

---

## Threat Event 002 — Unusual Admin Account Created
**Date:** 2026-03-17  
**Source Machine:** `WIN-OPS01`  
**Detected Via:** Windows Event Log — Event ID `4720` (User Account Created)  

**Details:**
- A new local user `svc-backup-new` was created at 02:34 AM outside a scheduled change window.
- No corresponding Change Request (CR) was filed.
- Account was immediately added to the **Administrators** group.

**Response:**
1. Queried Security log: `Get-WinEvent -LogName Security | Where-Object {$_.Id -eq 4720} | Select-Object -First 5`
2. Cross-referenced with change-log — no matching CR found.
3. Account was disabled pending review: `Disable-LocalUser -Name "svc-backup-new"`
4. Escalated to Tier 2 and notified team lead.

**Outcome:** Unauthorized account disabled. Full audit trail documented. Formal post-incident review scheduled.

---

## Threat Event 003 — Lateral Movement Attempt (Internal Recon)
**Date:** 2026-03-22  
**Source Machine:** `WIN-OPS01` → `LNX-OPS01`  
**Detected Via:** Network flow logs showing SYN packets from `10.0.0.15` sweeping ports 22, 80, 443, 5432 on `10.0.0.25`  

**Details:**
- WIN-OPS01 initiated a port sweep of LNX-OPS01 — not aligned with any maintenance task.
- Suggests potential compromised credential being used for lateral movement reconnaissance.

**Response:**
1. Isolated WIN-OPS01 from the internal subnet for forensic triage.
2. Verified running processes on WIN-OPS01: `Get-Process | Sort-Object CPU -Descending | Select -First 10`
3. Identified `PowerShell.exe` executing an unexpected encoded command block.
4. Killed the process and ran full AV scan.
5. Restored from last clean backup snapshot.

**Outcome:** Active threat neutralized. Compromised credential rotated. Incident handed off to Security team.

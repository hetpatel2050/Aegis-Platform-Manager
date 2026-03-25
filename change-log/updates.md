# Change Management Log

This repository tracks formally approved Change Requests (CR) within the Aegis Platform environment. All changes follow the ITIL change process: Identify → Assess Risk → Approve → Implement → Review.

---

## CR-001
**Date:** 2026-03-10  
**Author:** Het Patel (`hetpatel2050`)  
**Task:** Installed .NET 8.0 SDK/Runtime on WIN-OPS01 and validated sample console application execution.  
**Justification:** New backend services require the .NET 8 runtime to operate within the Windows Server environment.  
**System Impact:** `WIN-OPS01`  
**Risk Level:** Low  
**Rollback Plan:** Uninstall via `appwiz.cpl`; remove PATH environment variable entries.  
**Outcome:** ✅ Successful — Application compiled and executed correctly. Health Check app returns expected output.

---

## CR-002
**Date:** 2026-03-17  
**Author:** Riley Nguyen (`riley-nguyen-ops`)  
**Task:** Applied pending Ubuntu APT security patches (`openssl`, `libssl`, `curl`) to LNX-OPS01.  
**Justification:** Multiple CVEs rated MEDIUM–HIGH found in `openssl` requiring patch within the 14-day SLA window.  
**System Impact:** `LNX-OPS01`  
**Testing Steps:**
1. Created snapshot of LNX-OPS01 in VirtualBox before patching.
2. Ran `sudo apt update && sudo apt upgrade -y`.
3. Verified services (nginx, ssh) restarted cleanly post-upgrade.  
**Risk Level:** Medium  
**Rollback Plan:** Restore VirtualBox snapshot to pre-patch state.  
**Outcome:** ✅ Successful — All 14 packages upgraded. No service interruptions.

---

## CR-003
**Date:** 2026-03-22  
**Author:** Het Patel (`hetpatel2050`)  
**Task:** Hardened SSH configuration on LNX-OPS01 following Threat Event 001 (brute force).  
**Justification:** Multiple external SSH brute-force attempts intercepted; baseline hardening required.  
**Changes Made:**
- Set `PermitRootLogin no`
- Set `MaxAuthTries 3`
- Enabled `AllowUsers admin riley.nguyen`
- Configured `fail2ban` to auto-ban IPs after 5 auth failures.  
**Risk Level:** Low  
**Rollback Plan:** Restore `/etc/ssh/sshd_config` from backup. Uninstall `fail2ban`.  
**Outcome:** ✅ Successful — No further brute-force attempts observed in 72-hour monitoring window.

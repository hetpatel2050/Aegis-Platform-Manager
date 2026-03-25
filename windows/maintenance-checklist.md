# Windows Server Maintenance Checklist

These standard operating procedures (SOPs) should be executed during the approved monthly maintenance window to ensure platform stability and security.

## 1. System Updates (Patching)
- [ ] Open **Windows Update**.
- [ ] Click *Check for updates* and install all approved critical and security patches.
- [ ] If using WSUS, verify the server is communicating with the correct compliance group.

## 2. Disk Cleanup & Storage
- [ ] Check `C:\` drive capacity. Ensure at least 20% free space.
- [ ] Run `cleanmgr.exe` to remove temporary files and old Windows Update cache.
- [ ] Check IIS Log folders (`C:\inetpub\logs\LogFiles`) and compress/archive logs older than 30 days.

## 3. System Health & Integrity
- [ ] Run System File Checker to repair corrupted Windows binaries:
  ```cmd
  sfc /scannow
  ```
- [ ] Verify Component Store health:
  ```cmd
  DISM /Online /Cleanup-Image /ScanHealth
  ```

## 4. Event Viewer Review
- [ ] Open **Event Viewer** (`eventvwr.msc`).
- [ ] Check `Windows Logs > System` for Critical Errors or frequent Warnings (e.g., Disk/NTFS errors).
- [ ] Check `Windows Logs > Application` for repeated application crashes (.NET Runtime errors).

## 5. Service & Application Health
- [ ] Open `services.msc` and verify that all services set to **Automatic** are currently **Running**.
- [ ] Restart the IIS Service if hosting web applications:
  ```cmd
  iisreset
  ```

## 6. Restart & Backup Verification
- [ ] Verify that the nightly server snapshot or backup tool completed successfully.
- [ ] Perform a graceful restart of the server.
- [ ] Log back in and confirm the primary application is responsive.

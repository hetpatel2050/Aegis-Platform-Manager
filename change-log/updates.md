# Change Management Log

This repository tracks approved Change Requests (CR) within the Aegis Platform environment.

---

## CR-001
**Date:** 2026-03-25  
**Author:** Het Patel (`hetpatel2050`)  
**Task:** Installed .NET 8.0 SDK/Runtime and validated sample console application execution.  
**Justification:** New backend services require the .NET 8 runtime to operate within the Windows Server environment.  
**System Impact:** `WIN-OPS01`  
**Risk Level:** Low  
**Rollback Plan:** Uninstall the .NET SDK via `appwiz.cpl` and remove system PATH variables if compatibility issues occur.  
**Outcome:** **Successful**. Application compiled and executed network requests perfectly.

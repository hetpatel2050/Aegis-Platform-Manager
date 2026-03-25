# Aegis Platform Manager

A multi-platform environment management lab demonstrating enterprise server administration (Windows & Linux), .NET runtime configuration, security baselines, and formalized change management methodologies.

## 🎯 What This Lab Shows
- **Environment Setup/Admin:** Documenting and automating server builds and checkups.
- **.NET Environment Familiarity:** Hosting constraints and execution of modern .NET Core applications.
- **Security Hardening Basics:** Standardizing MFA, patching, and Least Privilege constraints.
- **Maintenance Checklist Thinking:** Organizing critical recurring tasks (Event logs, DISM, WSUS, backups).
- **Change Management Mindset:** Treating IT infrastructure as code by enforcing rollbacks and impact analyses via `change-log`.

## 💼 Resume Line Example
> *"Built and documented a multi-platform environment management lab covering Windows, Linux, .NET runtime setup, security checks, maintenance tasks, and platform support procedures."*

## 📂 Repository Contents
- `/windows/`: Dotnet installation guides and maintenance checklists for Windows Server.
- `/linux/`: Crucial admin basics (package managers, UFW, Systemd) for Ubuntu instances.
- `/security/`: Formal baseline framework for IAM, MFA, and endpoint protection.
- `/change-log/`: Simulated Change Request (CR) documentation for ITIL adherence.
- `/src/healthcheck-app/`: A sample C# .NET 8 console application demonstrating memory and egress tests.
- `/scripts/env-audit.py`: A simulated, automated environment auditor script checking baseline compliance constraints.

## 🚀 How to Run the Environment Audit Mock
Use the included python script to simulate an automated security and systems check across an enterprise node:
```bash
python3 scripts/env-audit.py
```

## 🧠 Interview Guide
**When they ask:** "How do you handle environment upgrades or platform maintenance?"

**You say:** 
> *"I treat environments systematically. In my Aegis Platform Manager home lab, I built a structured approach for multi-platform support. Before any upgrade, I establish Security Baselines incorporating MFA and the Principle of Least Privilege. Then, I write standard operating procedures for things like setting up .NET runtimes or patching Linux via APT. Finally, I log everything using a Change Management mindset—documenting the risk, the rollback plan, and the outcome—so the entire team has visibility into the platform's lifecycle."*

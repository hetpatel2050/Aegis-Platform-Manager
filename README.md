# Aegis Platform Manager

> A collaborative, multi-platform environment management lab demonstrating real-world Windows Server administration, Linux configuration, .NET application hosting, threat detection, security hardening, and ITIL-aligned change management.

**Contributors:** Hatim Materwala · Het Patel (`hetpatel2050`) &nbsp;|&nbsp; v1.2.0 &nbsp;|&nbsp; March 2026

---

## 📌 What This Lab Demonstrates
| Skill Area | Evidence in This Repo |
|---|---|
| Windows Server Admin | `windows/maintenance-checklist.md` SOPs |
| Linux Administration | `linux/admin-basics.md` UFW/systemd guide |
| .NET Runtime & Hosting | `src/healthcheck-app/` C# console app |
| Security Hardening | `security/baseline-checks.md` & `threat-log.md` |
| Change Management | `change-log/updates.md` (ITIL-style CR docs) |
| Network Troubleshooting | `scripts/port-scan.py` tool |
| Automated Env Auditing | `scripts/env-audit.py` — 7 live system checks |

---

## 📂 Repository Layout

```
Aegis-Platform-Manager/
├── CONTRIBUTORS.md          ← Team overview and contribution split
├── README.md
├── windows/
│   ├── dotnet-setup.md      ← .NET 8.0 installation & validation guide
│   └── maintenance-checklist.md
├── linux/
│   └── admin-basics.md      ← APT, UFW, systemd, permissions
├── security/
│   ├── baseline-checks.md   ← MFA, PoLP, patching framework
│   └── threat-log.md        ← Simulated SIEM/EDR incident analysis
├── change-log/
│   └── updates.md           ← ITIL Change Request records (CR-001–003)
├── src/healthcheck-app/
│   ├── Program.cs           ← .NET 8 app: system info + egress check
│   └── healthcheck-app.csproj
└── scripts/
    ├── env-audit.py         ← Full environment audit (7 checks)
    ├── port-scan.py         ← Standalone multi-host port scanner
    ├── windows-health-check.ps1
    └── linux-health-check.sh
```

---

## 🚀 Quick Start

### Run the Environment Auditor (cross-platform)
```bash
python3 scripts/env-audit.py
```
*Performs 7 real-time checks: System Identity, Disk, RAM, Network Connectivity, Port Scan, Security Baseline, Maintenance Compliance.*

### Run the Port Scanner
```bash
# Scan localhost ports 1–1024
python3 scripts/port-scan.py 127.0.0.1 1 1024

# Scan specific host on a narrow range
python3 scripts/port-scan.py 192.168.1.10 22 443
```

### Run the .NET Health Check App (Requires .NET 8 SDK)
```powershell
cd src/healthcheck-app
dotnet run
```

---

## 🧠 Interview Q&A Prep

**"How do you handle environment upgrades or platform maintenance?"**
> *"I treat infrastructure systematically. In my Aegis Platform Manager lab, I set up Security Baselines aligned to MFA and Principle of Least Privilege before any build. I wrote SOPs for .NET runtime setup on Windows and APT management on Ubuntu. Every change we made was logged with a risk assessment and rollback plan in a formal Change Log — so the entire team had visibility into the platform lifecycle."*

**"Have you dealt with security incidents?"**
> *"Yes. In my lab I simulated and documented three real-world scenarios: an SSH brute-force attack, an unauthorized admin account creation (caught via Windows Event ID 4720), and lateral movement reconnaissance. For each, I followed a structured response — isolate, analyse, patch, document."*
# Aegis-Platform-Manager

import platform
import os
import sys
import socket
import subprocess
import shutil
import time
import datetime

# ─────────────────────────────────────────────────────────────
#  COLORS
# ─────────────────────────────────────────────────────────────
R  = "\033[91m"   # Red
G  = "\033[92m"   # Green
Y  = "\033[93m"   # Yellow
B  = "\033[94m"   # Blue
C  = "\033[96m"   # Cyan
W  = "\033[97m"   # White
DIM = "\033[2m"
RST = "\033[0m"


def header(title):
    width = 52
    bar = "─" * width
    print(f"\n{C}{bar}{RST}")
    print(f"{C}  {W}{title}{RST}")
    print(f"{C}{bar}{RST}")


def ok(msg):    print(f"  {G}[  OK  ]{RST}  {msg}")
def warn(msg):  print(f"  {Y}[ WARN ]{RST}  {msg}")
def fail(msg):  print(f"  {R}[ FAIL ]{RST}  {msg}")
def info(msg):  print(f"  {DIM}[  --  ]{RST}  {msg}")


# ─────────────────────────────────────────────────────────────
#  1. SYSTEM IDENTITY
# ─────────────────────────────────────────────────────────────
def check_system_identity():
    header("System Identity")
    print(f"  {'Node Name':<20} {W}{platform.node()}{RST}")
    print(f"  {'OS':<20} {W}{platform.system()} {platform.release()}{RST}")
    print(f"  {'Machine Arch':<20} {W}{platform.machine()}{RST}")
    print(f"  {'Python Version':<20} {W}{platform.python_version()}{RST}")
    print(f"  {'Audit Timestamp':<20} {W}{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RST}")


# ─────────────────────────────────────────────────────────────
#  2. DISK USAGE (real)
# ─────────────────────────────────────────────────────────────
def check_disk():
    header("Disk Usage")
    total, used, free = shutil.disk_usage("/")
    pct = (used / total) * 100
    gb = lambda b: f"{b / (1024**3):.1f} GB"

    print(f"  {'Partition':<12} {'Total':<12} {'Used':<12} {'Free':<12} {'Usage %'}")
    print(f"  {'/':<12} {gb(total):<12} {gb(used):<12} {gb(free):<12} {pct:.1f}%")

    if pct < 70:
        ok(f"Disk usage is healthy at {pct:.1f}%.")
    elif pct < 85:
        warn(f"Disk usage at {pct:.1f}% — monitor closely.")
    else:
        fail(f"Disk usage CRITICAL at {pct:.1f}%! Immediate cleanup required.")


# ─────────────────────────────────────────────────────────────
#  3. MEMORY (real)
# ─────────────────────────────────────────────────────────────
def check_memory():
    header("Memory (RAM)")
    system = platform.system()
    if system == "Darwin":
        # Parse vm_stat on macOS
        try:
            out = subprocess.check_output("vm_stat", shell=True).decode()
            page_size = 4096
            pages_free = pages_active = pages_inactive = pages_wired = 0
            for line in out.splitlines():
                if "Pages free"        in line: pages_free     = int(line.split()[-1].strip("."))
                if "Pages active"      in line: pages_active   = int(line.split()[-1].strip("."))
                if "Pages inactive"    in line: pages_inactive  = int(line.split()[-1].strip("."))
                if "Pages wired down"  in line: pages_wired    = int(line.split()[-1].strip("."))

            total_pages = pages_free + pages_active + pages_inactive + pages_wired
            used_pages  = pages_active + pages_wired
            total_gb = total_pages * page_size / (1024**3)
            used_gb  = used_pages * page_size / (1024**3)
            free_gb  = pages_free * page_size / (1024**3)
            pct = (used_pages / total_pages) * 100 if total_pages else 0

            print(f"  {'Total RAM':<20} {total_gb:.1f} GB")
            print(f"  {'Used (Active+Wired)':<20} {used_gb:.1f} GB")
            print(f"  {'Free (approx)':<20} {free_gb:.1f} GB")
            print(f"  {'Usage %':<20} {pct:.1f}%")
            ok("Memory stats gathered.") if pct < 85 else warn(f"Memory usage elevated at {pct:.1f}%.")
        except Exception as e:
            warn(f"Could not parse vm_stat: {e}")
    elif system == "Linux":
        try:
            with open("/proc/meminfo") as f:
                lines = f.readlines()
            mem = {}
            for line in lines:
                parts = line.split()
                if len(parts) >= 2:
                    mem[parts[0].rstrip(":")] = int(parts[1])
            total_mb = mem.get("MemTotal", 0) / 1024
            free_mb  = mem.get("MemAvailable", 0) / 1024
            used_mb  = total_mb - free_mb
            pct = (used_mb / total_mb) * 100 if total_mb else 0
            print(f"  {'Total RAM':<20} {total_mb:.0f} MB")
            print(f"  {'Used':<20} {used_mb:.0f} MB")
            print(f"  {'Available':<20} {free_mb:.0f} MB")
            print(f"  {'Usage %':<20} {pct:.1f}%")
            ok("Memory stats gathered.") if pct < 85 else warn(f"Memory usage elevated at {pct:.1f}%.")
        except Exception as e:
            warn(f"Could not read /proc/meminfo: {e}")
    elif system == "Windows":
        try:
            import ctypes
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_uint32),("dwMemoryLoad",ctypes.c_uint32),
                             ("ullTotalPhys",ctypes.c_uint64),("ullAvailPhys",ctypes.c_uint64),
                             ("ullTotalPageFile",ctypes.c_uint64),("ullAvailPageFile",ctypes.c_uint64),
                             ("ullTotalVirtual",ctypes.c_uint64),("ullAvailVirtual",ctypes.c_uint64),
                             ("ullAvailExtendedVirtual",ctypes.c_uint64)]
            stat = MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(stat)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat))
            total_gb = stat.ullTotalPhys / (1024**3)
            avail_gb = stat.ullAvailPhys / (1024**3)
            pct = stat.dwMemoryLoad
            print(f"  Total RAM: {total_gb:.1f} GB | In Use: {pct}% | Available: {avail_gb:.1f} GB")
            ok("Memory stats gathered.") if pct < 85 else warn(f"Memory elevated at {pct}%.")
        except Exception as e:
            warn(f"Could not query memory: {e}")
    else:
        info("Memory check not supported on this platform.")


# ─────────────────────────────────────────────────────────────
#  4. NETWORK CONNECTIVITY
# ─────────────────────────────────────────────────────────────
def check_network():
    header("Network Connectivity")
    targets = [
        ("dns.google",      53,  "Google DNS"),
        ("github.com",      443, "GitHub (HTTPS)"),
        ("update.microsoft.com", 443, "Windows Update"),
    ]
    for host, port, label in targets:
        try:
            s = socket.create_connection((host, port), timeout=3)
            s.close()
            ok(f"{label:<30} reachable  [{host}:{port}]")
        except Exception:
            fail(f"{label:<30} UNREACHABLE [{host}:{port}]")


# ─────────────────────────────────────────────────────────────
#  5. PORT SCAN (common enterprise ports on localhost)
# ─────────────────────────────────────────────────────────────
def scan_local_ports():
    header("Local Port Scan  (127.0.0.1)")
    ports = {
        22:   "SSH",
        80:   "HTTP",
        443:  "HTTPS",
        3389: "RDP",
        1433: "MSSQL",
        3306: "MySQL",
        5432: "PostgreSQL",
        6379: "Redis",
        8080: "HTTP-Alt",
        5001: "Nexus ITSM API",
        5173: "Nexus Frontend",
    }
    open_ports = []
    for port, service in sorted(ports.items()):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.4)
        result = s.connect_ex(("127.0.0.1", port))
        s.close()
        if result == 0:
            warn(f"Port {port:<6} ({service}) is OPEN")
            open_ports.append(port)
        else:
            info(f"Port {port:<6} ({service}) closed")

    if open_ports:
        print(f"\n  {Y}Open ports detected: {open_ports} — review firewall rules.{RST}")
    else:
        ok("No unexpected open ports on localhost.")


# ─────────────────────────────────────────────────────────────
#  6. SECURITY BASELINE
# ─────────────────────────────────────────────────────────────
def check_security_baseline():
    header("Security Baseline Checks")
    system = platform.system()

    # --- MFA Status (simulated/advisory)
    info("MFA Status:             Advisory check only — verify via Identity Provider (Azure AD, Duo).")

    # --- Root / Admin Detection
    if system in ("Linux", "Darwin"):
        is_root = os.geteuid() == 0
        if is_root:
            fail("Running as ROOT — violates Principle of Least Privilege.")
        else:
            ok(f"Running as standard user '{os.getlogin()}'. Least Privilege: PASS")
    elif system == "Windows":
        try:
            import ctypes
            if ctypes.windll.shell32.IsUserAnAdmin():
                warn("Process is elevated (Admin). Ensure this is intentional.")
            else:
                ok("Running without elevation. Least Privilege: PASS")
        except:
            info("Cannot determine Windows elevation status.")

    # --- SSH Root Login (Linux only)
    if system == "Linux":
        try:
            with open("/etc/ssh/sshd_config") as f:
                content = f.read()
            if "PermitRootLogin yes" in content:
                fail("SSH PermitRootLogin is set to YES — disable immediately.")
            else:
                ok("SSH PermitRootLogin: DISABLED or not set to 'yes'.")
        except FileNotFoundError:
            info("sshd_config not found — SSH may not be installed.")

    # --- Firewall Status
    if system == "Darwin":
        try:
            out = subprocess.check_output(
                ["/usr/libexec/ApplicationFirewall/socketfilterfw", "--getglobalstate"],
                stderr=subprocess.DEVNULL
            ).decode().strip()
            if "enabled" in out.lower():
                ok(f"macOS Application Firewall: ENABLED.")
            else:
                warn(f"macOS Application Firewall: DISABLED. Enable in System Preferences > Security.")
        except Exception:
            info("Could not query macOS firewall state.")
    elif system == "Linux":
        try:
            ufw = subprocess.check_output(["sudo", "ufw", "status"], stderr=subprocess.DEVNULL).decode()
            if "active" in ufw.lower():
                ok("UFW Firewall: ACTIVE")
            else:
                warn("UFW Firewall: INACTIVE — run 'sudo ufw enable'")
        except Exception:
            info("UFW not available or not installed.")
    elif system == "Windows":
        info("Windows Firewall: run 'Get-NetFirewallProfile' in PowerShell to verify status.")

    # --- Password Age Estimate (macOS/Linux)
    if system in ("Darwin", "Linux"):
        try:
            pw_max_age = subprocess.check_output(
                f"chage -l $(whoami) 2>/dev/null | grep 'Password expires'",
                shell=True, stderr=subprocess.DEVNULL
            ).decode().strip()
            if pw_max_age:
                info(f"Password Policy: {pw_max_age}")
            else:
                info("Password expiry: No rotation policy detected (set one if on domain).")
        except:
            info("Password age check: N/A on this platform config.")


# ─────────────────────────────────────────────────────────────
#  7. MAINTENANCE CHECKS
# ─────────────────────────────────────────────────────────────
def check_maintenance():
    header("Maintenance & Compliance Checks")
    system = platform.system()

    # --- Pending Updates (macOS / Linux / Windows)
    if system == "Darwin":
        try:
            out = subprocess.check_output(
                ["softwareupdate", "-l"], stderr=subprocess.STDOUT
            ).decode()
            if "No new software" in out or "Software Update found no new software" in out:
                ok("macOS Software Updates: No pending updates.")
            else:
                lines = [l.strip() for l in out.splitlines() if l.strip().startswith("*")]
                warn(f"{len(lines)} pending macOS update(s). Run: softwareupdate -ia")
        except subprocess.CalledProcessError as e:
            out = e.output.decode()
            if "No new software" in out or "found no new software" in out:
                ok("macOS Software Updates: No pending updates.")
            else:
                warn("Could not fully determine pending macOS updates.")
    elif system == "Linux":
        try:
            subprocess.run(["sudo","apt","update","-qq"], check=True, capture_output=True)
            result = subprocess.check_output(["apt", "list", "--upgradable", "2>/dev/null"]).decode()
            count = len([l for l in result.splitlines() if "/" in l])
            if count == 0:
                ok("APT Packages: All up-to-date.")
            else:
                warn(f"{count} package(s) require update. Run: sudo apt upgrade -y")
        except Exception:
            info("Could not check APT updates.")
    elif system == "Windows":
        info("Windows Update: verify via PowerShell: Get-WindowsUpdate")

    # --- Temp/Cache files
    temp_dir = os.path.join(os.path.expanduser("~"), ".cache") if system != "Windows" else os.environ.get("TEMP","")
    if os.path.isdir(temp_dir):
        cache_size = sum(
            os.path.getsize(os.path.join(dp,f))
            for dp,dn,files in os.walk(temp_dir)
            for f in files
            if os.path.exists(os.path.join(dp,f))
        ) / (1024**2)
        if cache_size < 500:
            ok(f"User cache size: {cache_size:.1f} MB — within acceptable range.")
        else:
            warn(f"User cache size: {cache_size:.1f} MB — consider cleanup.")
    else:
        info("No standard cache/temp directory found to audit.")


# ─────────────────────────────────────────────────────────────
#  8. SUMMARY SCORECARD
# ─────────────────────────────────────────────────────────────
def print_summary():
    header("Audit Summary")
    print(f"""
  {G}✔{RST}  System identity captured
  {G}✔{RST}  Disk usage checked
  {G}✔{RST}  Memory stats gathered
  {G}✔{RST}  Network egress verified
  {G}✔{RST}  Local port scan completed
  {G}✔{RST}  Security baseline assessed
  {G}✔{RST}  Maintenance compliance checked

  {C}Developed by:{RST}
    {W}Het Patel{RST}  (hetpatel2050) — Security & Baseline Modules
    {W}Riley Nguyen{RST}             — Monitoring & Maintenance Modules

  {DIM}Aegis Platform Manager | v1.2.0 | March 2026{RST}
""")


# ─────────────────────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n{C}{'═'*52}")
    print(f"  AEGIS PLATFORM MANAGER — Environment Audit")
    print(f"{'═'*52}{RST}")
    time.sleep(0.3)

    check_system_identity()
    check_disk()
    check_memory()
    check_network()
    scan_local_ports()
    check_security_baseline()
    check_maintenance()
    print_summary()

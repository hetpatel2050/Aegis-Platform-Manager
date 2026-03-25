#!/usr/bin/env python3
"""
Aegis Platform Manager — Port Scanner Utility
Usage:  python3 scripts/port-scan.py [host] [start_port] [end_port]
        python3 scripts/port-scan.py 192.168.1.1 1 1024
"""

import sys
import socket
import time
import datetime

C  = "\033[96m"
G  = "\033[92m"
Y  = "\033[93m"
R  = "\033[91m"
W  = "\033[97m"
DIM = "\033[2m"
RST = "\033[0m"

WELL_KNOWN = {
    21: "FTP",        22: "SSH",         23: "Telnet",
    25: "SMTP",       53: "DNS",         80: "HTTP",
    110: "POP3",      143: "IMAP",       443: "HTTPS",
    445: "SMB",       3306: "MySQL",     3389: "RDP",
    5432: "PostgreSQL", 5900: "VNC",     6379: "Redis",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt", 27017: "MongoDB",
}

def scan(host, start, end, timeout=0.5):
    print(f"\n{C}{'═'*52}")
    print(f"  AEGIS PORT SCANNER")
    print(f"  Target: {W}{host}{C}  |  Range: {W}{start}–{end}{RST}")
    print(f"  Started: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{C}{'═'*52}{RST}\n")

    open_ports = []
    try:
        resolved_ip = socket.gethostbyname(host)
        if resolved_ip != host:
            print(f"  {DIM}Resolved {host} → {resolved_ip}{RST}\n")
    except socket.gaierror:
        print(f"  {R}Could not resolve hostname: {host}{RST}")
        sys.exit(1)

    total = end - start + 1
    for i, port in enumerate(range(start, end + 1)):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((resolved_ip, port))
        s.close()
        if result == 0:
            service = WELL_KNOWN.get(port, "unknown")
            banner = ""
            # Try a quick banner grab for common text-based services
            if port in (21, 22, 25, 80, 443):
                try:
                    bs = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    bs.settimeout(1)
                    bs.connect((resolved_ip, port))
                    raw = bs.recv(256)
                    bs.close()
                    banner = raw.decode(errors="ignore").strip()[:60]
                except:
                    pass
            flag = f"{Y}[OPEN]{RST}" if service == "unknown" else f"{G}[OPEN]{RST}"
            print(f"  {flag}  Port {W}{port:<6}{RST}  {C}{service:<14}{RST}  {DIM}{banner}{RST}")
            open_ports.append(port)

        # Progress indicator every 100 ports
        if total > 200 and (i + 1) % 100 == 0:
            pct = (i + 1) / total * 100
            print(f"  {DIM}Scanning... {pct:.0f}% complete{RST}", end="\r")

    print(f"\n{C}{'─'*52}{RST}")
    if open_ports:
        print(f"  Scan complete. {G}{len(open_ports)} open port(s){RST} found: {W}{open_ports}{RST}")
    else:
        print(f"  Scan complete. {G}No open ports found{RST} in range {start}–{end}.")
    print(f"{C}{'─'*52}{RST}\n")


if __name__ == "__main__":
    host  = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end   = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
    scan(host, start, end)

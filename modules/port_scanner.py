#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
import re
from utils.colors import success, info, warn, dead, Colors

class PortScanner:
    def __init__(self, target, ports, stealth=False):
        self.target  = target
        self.ports   = ports
        self.stealth = stealth

    def run(self):
        results = {"open_ports": [], "raw": ""}

        # Build nmap command
        if self.stealth:
            cmd = ["nmap", "-sS", "-T2", "-p", self.ports, "--open", self.target]
            info("Stealth mode: SYN scan (-sS -T2)")
        else:
            cmd = ["nmap", "-sV", "-sC", "-T4", "-p", self.ports, "--open", self.target]
            info("Aggressive mode: Version + Script scan (-sV -sC -T4)")

        info(f"Running: {' '.join(cmd)}")

        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            output = proc.stdout
            results["raw"] = output

            # Parse open ports
            for line in output.splitlines():
                match = re.match(r"(\d+)/(tcp|udp)\s+open\s+(\S+)(.*)", line)
                if match:
                    port    = match.group(1)
                    proto   = match.group(2)
                    service = match.group(3)
                    version = match.group(4).strip()
                    results["open_ports"].append({
                        "port": port,
                        "proto": proto,
                        "service": service,
                        "version": version
                    })
                    success(f"Port {Colors.RED}{port}/{proto}{Colors.RESET} — {Colors.YELLOW}{service}{Colors.RESET} {version}")

            if not results["open_ports"]:
                warn("No open ports found in range.")

        except FileNotFoundError:
            warn("Nmap not found. Install with: sudo apt install nmap")
            results["error"] = "nmap not installed"
        except subprocess.TimeoutExpired:
            warn("Nmap scan timed out.")
            results["error"] = "timeout"

        return results

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import socket
import subprocess
from utils.colors import success, info, warn, dead, error, Colors

RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA", "PTR"]

class DNSEnum:
    def __init__(self, target, timeout=5):
        self.target  = target
        self.timeout = timeout

    def run(self):
        results = {"records": {}, "zone_transfer": None}

        info(f"Enumerating DNS records for: {Colors.RED}{self.target}{Colors.RESET}")

        for rtype in RECORD_TYPES:
            try:
                proc = subprocess.run(
                    ["dig", "+short", self.target, rtype],
                    capture_output=True, text=True, timeout=self.timeout
                )
                output = proc.stdout.strip()
                if output:
                    results["records"][rtype] = output.splitlines()
                    success(f"{Colors.YELLOW}{rtype:6}{Colors.RESET} → {output.replace(chr(10), ' | ')}")
                else:
                    dead(f"{rtype:6} → no record")
            except FileNotFoundError:
                warn("dig not found. Install with: sudo apt install dnsutils")
                break
            except subprocess.TimeoutExpired:
                warn(f"DNS lookup timed out for {rtype}")

        # Zone transfer attempt
        info("Attempting zone transfer (AXFR)...")
        ns_records = results["records"].get("NS", [])
        for ns in ns_records:
            ns = ns.rstrip(".")
            try:
                proc = subprocess.run(
                    ["dig", f"@{ns}", self.target, "AXFR"],
                    capture_output=True, text=True, timeout=10
                )
                if "XFR size" in proc.stdout:
                    success(f"Zone transfer SUCCESS on {ns}!")
                    results["zone_transfer"] = proc.stdout
                else:
                    dead(f"Zone transfer refused on {ns}")
            except Exception:
                pass

        return results

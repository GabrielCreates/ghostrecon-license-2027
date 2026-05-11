#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
import re
from utils.colors import success, info, warn, dead, Colors

FIELDS = [
    "Domain Name", "Registrar", "Creation Date", "Expiry Date",
    "Updated Date", "Name Server", "Registrant", "Country",
    "Admin Email", "Tech Email", "DNSSEC", "Status"
]

class WhoisLookup:
    def __init__(self, target, timeout=10):
        self.target  = target
        self.timeout = timeout

    def run(self):
        results = {"data": {}, "raw": ""}
        info(f"Running WHOIS on: {Colors.RED}{self.target}{Colors.RESET}")

        try:
            proc = subprocess.run(
                ["whois", self.target],
                capture_output=True, text=True, timeout=self.timeout
            )
            raw = proc.stdout
            results["raw"] = raw

            for field in FIELDS:
                pattern = rf"(?i){re.escape(field)}\s*:\s*(.+)"
                matches = re.findall(pattern, raw)
                if matches:
                    value = matches[0].strip()
                    results["data"][field] = value
                    success(f"{Colors.YELLOW}{field:20}{Colors.RESET} → {value}")
                else:
                    dead(f"{field:20} → not found")

        except FileNotFoundError:
            warn("whois not found. Install with: sudo apt install whois")
            results["error"] = "whois not installed"
        except subprocess.TimeoutExpired:
            warn("WHOIS lookup timed out.")

        return results

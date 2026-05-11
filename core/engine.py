#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import os
from datetime import datetime
from utils.colors import Colors, title, info, success, warn, error
from modules.port_scanner import PortScanner
from modules.dns_enum import DNSEnum
from modules.whois_lookup import WhoisLookup
from modules.web_enum import WebEnum
from modules.subdomain_enum import SubdomainEnum
from report.generator import ReportGenerator

class ReconEngine:
    def __init__(self, args):
        self.target   = args.target
        self.modules  = args.modules
        self.ports    = args.ports
        self.output   = args.output
        self.timeout  = args.timeout
        self.threads  = args.threads
        self.wordlist = args.wordlist
        self.stealth  = args.stealth
        self.results  = {}
        self.start_time = datetime.now()

    def run(self):
        info(f"Target    : {Colors.RED}{self.target}{Colors.RESET}")
        info(f"Modules   : {Colors.YELLOW}{', '.join(self.modules)}{Colors.RESET}")
        info(f"Threads   : {self.threads}")
        info(f"Stealth   : {'ON' if self.stealth else 'OFF'}")
        info(f"Started   : {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}")

        run_all = 'all' in self.modules

        if run_all or 'whois' in self.modules:
            self._run_module("WHOIS LOOKUP", WhoisLookup(self.target, self.timeout))

        if run_all or 'dns' in self.modules:
            self._run_module("DNS ENUMERATION", DNSEnum(self.target, self.timeout))

        if run_all or 'subdomain' in self.modules:
            self._run_module("SUBDOMAIN ENUMERATION", SubdomainEnum(self.target, self.wordlist, self.threads, self.timeout))

        if run_all or 'portscan' in self.modules:
            self._run_module("PORT SCAN (NMAP)", PortScanner(self.target, self.ports, self.stealth))

        if run_all or 'web' in self.modules:
            self._run_module("WEB DIRECTORY ENUM", WebEnum(self.target, self.wordlist, self.threads, self.timeout))

        self._finish()

    def _run_module(self, name, module):
        title(name)
        try:
            result = module.run()
            self.results[name] = result
        except Exception as e:
            error(f"Module failed: {e}")
            self.results[name] = {"error": str(e)}

    def _finish(self):
        elapsed = (datetime.now() - self.start_time).seconds
        title("MISSION COMPLETE")
        success(f"Target    : {self.target}")
        success(f"Duration  : {elapsed}s")
        success(f"Modules   : {len(self.results)} completed")

        os.makedirs(self.output, exist_ok=True)
        reporter = ReportGenerator(self.target, self.results, self.start_time, self.output)
        reporter.save_html()
        reporter.save_txt()

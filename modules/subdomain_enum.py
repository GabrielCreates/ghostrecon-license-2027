#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import socket
import concurrent.futures
from utils.colors import success, info, warn, dead, Colors

DEFAULT_SUBS = [
    "www", "mail", "ftp", "admin", "vpn", "api", "dev", "staging",
    "test", "beta", "portal", "blog", "shop", "store", "app",
    "remote", "ssh", "smtp", "pop", "imap", "ns1", "ns2", "mx",
    "webmail", "cpanel", "dashboard", "git", "gitlab", "jenkins",
    "jira", "confluence", "monitor", "status", "cdn", "media",
    "static", "assets", "auth", "login", "secure", "internal",
    "intranet", "corp", "backup", "db", "mysql", "postgres", "redis",
    "elastic", "kibana", "grafana", "prometheus", "docker", "k8s"
]

class SubdomainEnum:
    def __init__(self, target, wordlist=None, threads=50, timeout=3):
        self.target   = target
        self.wordlist = wordlist
        self.threads  = threads
        self.timeout  = timeout

    def run(self):
        results = {"found": []}
        subdomains = self._load_wordlist()

        info(f"Enumerating {len(subdomains)} subdomains for: {Colors.RED}{self.target}{Colors.RESET}")
        socket.setdefaulttimeout(self.timeout)

        found_count = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = {executor.submit(self._check, sub): sub for sub in subdomains}
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    results["found"].append(result)
                    found_count += 1
                    success(f"{Colors.RED}{result['subdomain']:40}{Colors.RESET} → {Colors.YELLOW}{result['ip']}{Colors.RESET}")

        if found_count == 0:
            warn("No subdomains found.")
        else:
            info(f"Total found: {Colors.RED}{found_count}{Colors.RESET}")

        return results

    def _check(self, sub):
        full = f"{sub}.{self.target}"
        try:
            ip = socket.gethostbyname(full)
            return {"subdomain": full, "ip": ip}
        except socket.gaierror:
            return None

    def _load_wordlist(self):
        if self.wordlist:
            try:
                with open(self.wordlist, "r", errors="ignore") as f:
                    words = [line.strip() for line in f if line.strip()]
                    info(f"Loaded {len(words)} words from wordlist.")
                    return words
            except FileNotFoundError:
                warn(f"Wordlist not found: {self.wordlist}. Using built-in list.")
        return DEFAULT_SUBS

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import urllib.request
import concurrent.futures
from utils.colors import success, info, warn, dead, Colors

DEFAULT_DIRS = [
    "admin", "login", "dashboard", "panel", "wp-admin", "administrator",
    "phpmyadmin", "api", "v1", "v2", "api/v1", "api/v2", "swagger",
    "docs", "backup", "backups", "config", "configs", ".git", ".env",
    "robots.txt", "sitemap.xml", "wp-login.php", "xmlrpc.php",
    "upload", "uploads", "files", "images", "static", "assets",
    "css", "js", "vendor", "node_modules", "includes", "src",
    "test", "tests", "dev", "staging", "beta", "old", "tmp",
    "logs", "log", "error_log", "access_log", "debug",
    "console", "shell", "cmd", "exec", "cgi-bin",
    "server-status", "server-info", ".htaccess", ".htpasswd",
    "web.config", "crossdomain.xml", "clientaccesspolicy.xml",
    "index.php", "index.html", "index.bak", "info.php", "phpinfo.php"
]

STATUS_COLORS = {
    200: Colors.GREEN,
    201: Colors.GREEN,
    301: Colors.CYAN,
    302: Colors.CYAN,
    401: Colors.YELLOW,
    403: Colors.YELLOW,
    500: Colors.RED,
}

class WebEnum:
    def __init__(self, target, wordlist=None, threads=50, timeout=5):
        self.target   = target
        self.wordlist = wordlist
        self.threads  = threads
        self.timeout  = timeout

        # Determine base URL
        if target.startswith("http"):
            self.base_url = target.rstrip("/")
        else:
            self.base_url = f"http://{target}"

    def run(self):
        results = {"found": []}
        paths = self._load_wordlist()

        info(f"Web enum on: {Colors.RED}{self.base_url}{Colors.RESET} ({len(paths)} paths)")

        with concurrent.futures.ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = {executor.submit(self._probe, path): path for path in paths}
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    results["found"].append(result)
                    color = STATUS_COLORS.get(result["status"], Colors.WHITE)
                    success(f"{color}[{result['status']}]{Colors.RESET} {result['url']:60} ({result['size']} bytes)")

        if not results["found"]:
            warn("No interesting paths found.")

        return results

    def _probe(self, path):
        url = f"{self.base_url}/{path}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (GhostRecon/2.0)"})
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                size = len(resp.read())
                status = resp.status
                if status not in (404,):
                    return {"url": url, "status": status, "size": size}
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 500):
                return {"url": url, "status": e.code, "size": 0}
        except Exception:
            pass
        return None

    def _load_wordlist(self):
        if self.wordlist:
            try:
                with open(self.wordlist, "r", errors="ignore") as f:
                    words = [line.strip() for line in f if line.strip()]
                    info(f"Loaded {len(words)} paths from wordlist.")
                    return words
            except FileNotFoundError:
                warn(f"Wordlist not found. Using built-in list.")
        return DEFAULT_DIRS

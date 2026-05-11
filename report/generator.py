#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
from datetime import datetime
from utils.colors import success, info

class ReportGenerator:
    def __init__(self, target, results, start_time, output_dir):
        self.target     = target
        self.results    = results
        self.start_time = start_time
        self.output_dir = output_dir
        ts = start_time.strftime("%Y%m%d_%H%M%S")
        safe = target.replace(".", "_").replace("/", "_")
        self.base_name  = f"{safe}_{ts}"

    def save_txt(self):
        path = os.path.join(self.output_dir, f"{self.base_name}.txt")
        with open(path, "w") as f:
            f.write("=" * 60 + "\n")
            f.write("  GHOSTRECON — RECON REPORT\n")
            f.write("=" * 60 + "\n")
            f.write(f"  Target  : {self.target}\n")
            f.write(f"  Date    : {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"  Authors : Matheus & Gabriel\n")
            f.write("=" * 60 + "\n\n")
            for module, data in self.results.items():
                f.write(f"\n[{module}]\n")
                f.write(json.dumps(data, indent=2, default=str) + "\n")
        success(f"TXT report saved: {path}")

    def save_html(self):
        path = os.path.join(self.output_dir, f"{self.base_name}.html")
        with open(path, "w") as f:
            f.write(self._build_html())
        success(f"HTML report saved: {path}")

    def _build_html(self):
        modules_html = ""
        for module, data in self.results.items():
            modules_html += f"""
            <div class="module">
                <h2>{module}</h2>
                <pre>{json.dumps(data, indent=2, default=str)}</pre>
            </div>"""

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GhostRecon Report — {self.target}</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: #0a0a0a; color: #c9d1d9; font-family: 'Courier New', monospace; padding: 2rem; }}
  h1 {{ color: #ff4444; font-size: 1.8rem; border-bottom: 1px solid #ff4444; padding-bottom: 1rem; margin-bottom: 1rem; }}
  h2 {{ color: #ff6666; margin: 1.5rem 0 0.5rem; font-size: 1rem; text-transform: uppercase; letter-spacing: 2px; }}
  .meta {{ color: #888; font-size: 0.85rem; margin-bottom: 2rem; }}
  .meta span {{ color: #ff4444; }}
  .module {{ background: #111; border: 1px solid #1e1e1e; border-left: 3px solid #ff4444; padding: 1rem 1.5rem; margin-bottom: 1.5rem; border-radius: 4px; }}
  pre {{ font-size: 0.8rem; overflow-x: auto; white-space: pre-wrap; color: #aaa; line-height: 1.6; }}
  .badge {{ display: inline-block; background: #ff4444; color: #000; padding: 2px 8px; border-radius: 3px; font-size: 0.75rem; font-weight: bold; margin-left: 8px; }}
</style>
</head>
<body>
<h1>&#128123; GhostRecon — Recon Report</h1>
<div class="meta">
  Target: <span>{self.target}</span> &nbsp;|&nbsp;
  Date: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')} &nbsp;|&nbsp;
  Authors: <span>Matheus &amp; Gabriel</span> &nbsp;|&nbsp;
  Modules: <span>{len(self.results)}</span>
</div>
{modules_html}
</body>
</html>"""

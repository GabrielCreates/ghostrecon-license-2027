#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
from utils.colors import Colors

class CLI:
    def parse(self):
        parser = argparse.ArgumentParser(
            prog='ghostrecon',
            description=f'{Colors.RED}GhostRecon — Advanced Offensive Recon Framework{Colors.RESET}',
            formatter_class=argparse.RawTextHelpFormatter
        )

        parser.add_argument(
            '-t', '--target',
            required=True,
            help='Target IP or domain (e.g. 192.168.1.1 or example.com)'
        )
        parser.add_argument(
            '-m', '--modules',
            nargs='+',
            choices=['portscan', 'dns', 'web', 'whois', 'subdomain', 'all'],
            default=['all'],
            help=(
                'Modules to run:\n'
                '  portscan  - Nmap port scanner\n'
                '  dns       - DNS enumeration\n'
                '  web       - Web directory brute force\n'
                '  whois     - WHOIS lookup\n'
                '  subdomain - Subdomain enumeration\n'
                '  all       - Run everything (default)'
            )
        )
        parser.add_argument(
            '-p', '--ports',
            default='1-1000',
            help='Port range (default: 1-1000)'
        )
        parser.add_argument(
            '-o', '--output',
            default='reports',
            help='Output directory for reports (default: reports/)'
        )
        parser.add_argument(
            '--timeout',
            type=int,
            default=5,
            help='Timeout in seconds (default: 5)'
        )
        parser.add_argument(
            '--threads',
            type=int,
            default=50,
            help='Number of threads (default: 50)'
        )
        parser.add_argument(
            '--wordlist',
            default='/usr/share/wordlists/dirb/common.txt',
            help='Wordlist for directory/subdomain brute force'
        )
        parser.add_argument(
            '--stealth',
            action='store_true',
            help='Enable stealth mode (slower but less detectable)'
        )

        return parser.parse_args()

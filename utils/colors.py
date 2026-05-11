#!/usr/bin/env python3
# -*- coding: utf-8 -*-

class Colors:
    RED     = '\033[91m'
    GREEN   = '\033[92m'
    YELLOW  = '\033[93m'
    BLUE    = '\033[94m'
    CYAN    = '\033[96m'
    WHITE   = '\033[97m'
    MAGENTA = '\033[95m'
    BOLD    = '\033[1m'
    RESET   = '\033[0m'
    DARK    = '\033[90m'

def success(msg): print(f"  {Colors.GREEN}[+]{Colors.RESET} {msg}")
def info(msg):    print(f"  {Colors.CYAN}[*]{Colors.RESET} {msg}")
def warn(msg):    print(f"  {Colors.YELLOW}[!]{Colors.RESET} {msg}")
def error(msg):   print(f"  {Colors.RED}[-]{Colors.RESET} {msg}")
def dead(msg):    print(f"  {Colors.DARK}[~]{Colors.RESET} {msg}")
def title(msg):   print(f"\n  {Colors.RED}{Colors.BOLD}{'='*55}{Colors.RESET}\n  {Colors.RED}{Colors.BOLD}  {msg}{Colors.RESET}\n  {Colors.RED}{Colors.BOLD}{'='*55}{Colors.RESET}")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from utils.colors import Colors

BANNER = r"""
  ██████╗ ██╗  ██╗ ██████╗ ███████╗████████╗
 ██╔════╝ ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝
 ██║  ███╗███████║██║   ██║███████╗   ██║
 ██║   ██║██╔══██║██║   ██║╚════██║   ██║
 ╚██████╔╝██║  ██║╚██████╔╝███████║   ██║
  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝

 ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗
 ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║
 ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║
 ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║
 ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║
 ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝╚═╝  ╚═══╝
"""

INFO = """
  ╔══════════════════════════════════════════════════════╗
  ║   Advanced Offensive Reconnaissance Framework        ║
  ║   Red Team Edition  |  Kali Linux                    ║
  ║   Authors : USR2 & GR7                               ║
  ║   Version : 2.0.0   |  For authorized use only       ║
  ╚══════════════════════════════════════════════════════╝
"""


def print_banner():
    print(Colors.RED + BANNER + Colors.RESET)
    print(Colors.CYAN + INFO + Colors.RESET)
    print(Colors.YELLOW + WARNING + Colors.RESET)

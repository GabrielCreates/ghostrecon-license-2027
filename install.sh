#!/bin/bash
# GhostRecon - Kali Linux Installer

RED='\033[91m'
GREEN='\033[92m'
YELLOW='\033[93m'
RESET='\033[0m'

echo -e "${RED}"
echo "  ╔══════════════════════════════════════╗"
echo "  ║   GhostRecon — Kali Installer        ║"
echo "  ║   Authors: USR2 & GR7                ║"
echo "  ╚══════════════════════════════════════╝"
echo -e "${RESET}"

echo -e "${YELLOW}[*] Updating package list...${RESET}"
apt-get update -qq

echo -e "${YELLOW}[*] Installing dependencies...${RESET}"
apt-get install -y -qq nmap whois dnsutils python3 python3-pip

echo -e "${YELLOW}[*] Making ghostrecon executable...${RESET}"
chmod +x ghostrecon.py

echo -e "${YELLOW}[*] Creating symlink in /usr/local/bin...${RESET}"
ln -sf "$(pwd)/ghostrecon.py" /usr/local/bin/ghostrecon

echo -e "${GREEN}[+] Installation complete!${RESET}"
echo -e "${GREEN}[+] Usage: ghostrecon -t <target> -m all${RESET}"
echo ""
echo -e "${RED}  ⚠  Use only on systems you own or have permission to test.${RESET}"

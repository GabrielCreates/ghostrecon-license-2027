# 👻 GhostRecon — Advanced Offensive Reconnaissance 

```
  ██████╗ ██╗  ██╗ ██████╗ ███████╗████████╗
 ██╔════╝ ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝
 ██║  ███╗███████║██║   ██║███████╗   ██║
 ██║   ██║██╔══██║██║   ██║╚════██║   ██║
 ╚██████╔╝██║  ██║╚██████╔╝███████║   ██║
  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝
   Red Team Edition GR7 | Kali Linux | Python 3
```

[![Python](https://img.shields.io/badge/Python-3.8+-red?logo=python&logoColor=white)](https://python.org)
[![Kali Linux](https://img.shields.io/badge/Kali-Linux-blue?logo=kalilinux&logoColor=white)](https://kali.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Red Team](https://img.shields.io/badge/Red%20Team-Recon-red)](https://github.com)

--
## ⚡ Features

- 🔍 **Port Scanning** — Integração com Nmap (SYN scan stealth ou aggressive mode)
- 🌐 **DNS Enumeration** — Todos os tipos de registro + tentativa de Zone Transfer (AXFR)
- 🕵️ **Subdomain Enumeration** — Multi-threaded com wordlists customizáveis
- 📁 **Web Directory Enum** — Brute force de diretórios e arquivos sensíveis
- 📋 **WHOIS Lookup** — Coleta de dados do registrante, datas, nameservers
- 📊 **Relatórios automáticos** — HTML dark mode + TXT para documentação
- 👻 **Stealth Mode** — Modo furtivo com scan mais lento e menos detectável
- 🔴 **Red Team ready** — Estrutura modular, fácil de estender de Gabriel Rocha de Souza

---

## 🖥️ Requisitos

- Kali Linux (recomendado) ou qualquer Debian/Ubuntu
- Python 3.8+
- Ferramentas: `nmap`, `whois`, `dnsutils`

---

## 🚀 Instalação

```bash
git clone https://github.com/SEU_USUARIO/ghostrecon.git
cd ghostrecon
sudo bash install.sh
```

---

### Argumentos

| Argumento | Descrição | Padrão |
|-----------|-----------|--------|
| `-t, --target` | IP ou domínio alvo | obrigatório |
| `-m, --modules` | Módulos: `portscan dns web whois subdomain all` | `all` |
| `-p, --ports` | Range de portas | `1-1000` |
| `-o, --output` | Diretório de relatórios | `reports/` |
| `--threads` | Número de threads | `50` |
| `--timeout` | Timeout em segundos | `5` |
| `--wordlist` | Wordlist customizada | Kali default |
| `--stealth` | Modo furtivo | off |

---

## 📸 Output

```

  ═══════════════════════════════════════════════════
    WHOIS LOOKUP
  ═══════════════════════════════════════════════════
  [+] Registrar            → MarkMonitor Inc.
  [+] Creation Date        → 1994-06-01
  [+] Name Server          → ns1.example.com

  ═══════════════════════════════════════════════════
    PORT SCAN (NMAP)
  ═══════════════════════════════════════════════════
  [+] Port 22/tcp  — ssh     OpenSSH 6.6.1p1
  [+] Port 80/tcp  — http    Apache 2.4
  [+] Port 9929/tcp — unknown

  ═══════════════════════════════════════════════════
    MISSION COMPLETE
  ═══════════════════════════════════════════════════
  [+] Duration  : 42s
  [+] HTML report saved: reports/scanme_nmap_org_20250510.html
```

---

## 🗂️ Estrutura

```
ghostrecon/
├── ghostrecon.py          # Entry point
├── install.sh             # Kali installer
├── requirements.txt
├── cli/
│   └── interface.py       # Argument parser
├── core/
│   ├── banner.py          # ASCII banner
│   └── engine.py          # Orchestrator
├── modules/
│   ├── port_scanner.py    # Nmap integration
│   ├── dns_enum.py        # DNS + Zone Transfer
│   ├── whois_lookup.py    # WHOIS
│   ├── subdomain_enum.py  # Multi-threaded subdomain bruteforce
│   └── web_enum.py        # Web directory enumeration
├── report/
│   └── generator.py       # HTML + TXT reports
└── utils/
    └── colors.py          # Terminal colors
```

## 👥 Autores

| Nome | GitHub |
|------|--------|
| Gabriel | [@GabrielCreates](https://github.com/GabrielCreates) |

---


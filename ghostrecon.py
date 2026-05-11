

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.banner import print_banner
from core.engine import ReconEngine
from cli.interface import CLI

def main():
    print_banner()
    cli = CLI()
    args = cli.parse()
    engine = ReconEngine(args)
    engine.run()

if __name__ == "__main__":
    if os.name != 'nt' and os.geteuid() != 0:
        print("\n  [!] Tip: Run as root for full capabilities: sudo python3 ghostrecon.py\n")
    main()

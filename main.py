"""Entry point for Devices Tycoon MegaMod v5 Installer."""

import sys

from src.gui.app import run_gui
from src.patcher.c3ab import install_mod, uninstall_mod


def main() -> None:
    if len(sys.argv) >= 3 and sys.argv[1] == "--install":
        print(install_mod(sys.argv[2]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "--uninstall":
        print(uninstall_mod(sys.argv[2]))
    else:
        run_gui()


if __name__ == "__main__":
    main()

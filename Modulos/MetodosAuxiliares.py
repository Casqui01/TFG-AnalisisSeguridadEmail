import os

try:
    from colorama import init as colorama_init
    from colorama import Fore, Style
    colorama_init(autoreset=True)
except ImportError:
    class _NoFore:
        CYAN = GREEN = YELLOW = RED = MAGENTA = RESET = ""

    class _NoStyle:
        RESET_ALL = ""

    Fore = _NoFore()
    Style = _NoStyle()


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


def colored(text, color):
    return f"{color}{text}{Style.RESET_ALL}" if color else text

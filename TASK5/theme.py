from colorama import Fore, Style, init

init(autoreset=True)

def success(text):
    return Fore.GREEN + text + Style.RESET_ALL

def error(text):
    return Fore.RED + text + Style.RESET_ALL

def warning(text):
    return Fore.YELLOW + text + Style.RESET_ALL

def info(text):
    return Fore.CYAN + text + Style.RESET_ALL

def title(text):
    return Fore.MAGENTA + text + Style.RESET_ALL

def menu(text):
    return Fore.BLUE + text + Style.RESET_ALL
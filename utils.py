import os
import sys

# Color constants
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_banner():
    # Attempt to clear terminal gracefully format
    os.system('cls' if os.name == 'nt' else 'clear')
    banner = f"""{Colors.OKBLUE}{Colors.BOLD}
  ____      _                 _____           _ _    _ _   
 / ___|   _| |__   ___ _ __  |_   _|__   ___ | | | _(_) |_ 
| |  | | | | '_ \ / _ \ '__|   | |/ _ \ / _ \| | |/ / | __|
| |__| |_| | |_) |  __/ |      | | (_) | (_) | |   <| | |_ 
 \____\__, |_.__/ \___|_|      |_|\___/ \___/|_|_|\_\_|\__|
      |___/                                                
    {Colors.WARNING}>> Advanced Cyber Security Toolkit <<{Colors.ENDC}
    """
    print(banner)

def print_success(msg):
    print(f"{Colors.OKGREEN}[+] {msg}{Colors.ENDC}")

def print_warning(msg):
    print(f"{Colors.WARNING}[!] {msg}{Colors.ENDC}")

def print_error(msg):
    print(f"{Colors.FAIL}[-] {msg}{Colors.ENDC}")

def print_info(msg):
    print(f"{Colors.OKCYAN}[*] {msg}{Colors.ENDC}")

def menu_option(idx, msg):
    print(f"  {Colors.BOLD}{Colors.OKBLUE}[{idx}]{Colors.ENDC} {msg}")

def get_input(prompt):
    return input(f"{Colors.BOLD}{Colors.WARNING}{prompt}{Colors.ENDC}")

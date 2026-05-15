import sys
import getpass
from utils import print_banner, menu_option, get_input, print_success, print_error
from db_handler import authenticate, save_scan, get_history
from port_scanner import run_port_scanner
from password_checker import run_password_checker
from log_analyzer import run_log_analyzer
from vuln_scanner import run_vuln_scanner

def login():
    print_banner()
    print("Welcome to the Cyber Security Toolkit!")
    print("Please log in (Default admin/admin123)\n")
    
    attempts = 3
    while attempts > 0:
        username = input("Username: ")
        password = getpass.getpass("Password: ")
        
        if authenticate(username, password):
            print_success("Login successful!\n")
            return True
        else:
            attempts -= 1
            print_error(f"Invalid credentials. {attempts} attempts left.\n")
            
    print_error("Access Denied. Exiting.")
    sys.exit(1)

def show_history():
    print("\n--- Recent Scans ---")
    history = get_history()
    if not history:
        print("No history available.")
    else:
        for row in history:
            print(f"[{row[1]}] {row[2]} -> {row[3]}")
    print("--------------------\n")

def main_menu():
    while True:
        print_banner()
        menu_option(1, "Port Scanner")
        menu_option(2, "Password Strength Checker")
        menu_option(3, "Log Analyzer")
        menu_option(4, "Basic Vulnerability Scanner")
        menu_option(5, "View Scan History")
        menu_option(6, "Exit")
        
        choice = get_input("\nSelect an option [1-6]: ")
        
        if choice == '1':
            target, result = run_port_scanner()
            save_scan("Port Scanner", target, result)
        elif choice == '2':
            target, result = run_password_checker()
            save_scan("Password Checker", target, result)
        elif choice == '3':
            target, result = run_log_analyzer()
            save_scan("Log Analyzer", target, result)
        elif choice == '4':
            target, result = run_vuln_scanner()
            save_scan("Vuln Scanner", target, result)
        elif choice == '5':
            show_history()
        elif choice == '6':
            print_success("Exiting toolkit. Stay safe!")
            sys.exit(0)
        else:
            print_error("Invalid option. Please try again.")

        input("\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    if login():
        main_menu()

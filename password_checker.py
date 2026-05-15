import re
import getpass
from utils import print_success, print_warning, print_error, print_info

def check_password_strength(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Include at least one uppercase letter.")

    # Lowercase
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Include at least one lowercase letter.")

    # Numbers
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Include at least one number.")

    # Special characters
    if re.search(r'[@$!%*?&_#]', password):
        score += 1
    else:
        feedback.append("Include at least one special character (@, $, !, %, *, ?, &, _, #).")

    return score, feedback

def run_password_checker():
    # getpass conceals password typing natively
    password = getpass.getpass("Enter password to check (input is hidden): ")
    score, feedback = check_password_strength(password)
    
    if score >= 5:
        strength = "Strong"
        print_success(f"Strength: {strength} [Score: {score}/6]")
    elif score >= 3:
        strength = "Medium"
        print_warning(f"Strength: {strength} [Score: {score}/6]")
    else:
        strength = "Weak"
        print_error(f"Strength: {strength} [Score: {score}/6]")
        
    if feedback:
        print_info("Suggestions for improvement:")
        for tip in feedback:
            print(f"  - {tip}")
            
    # Mask password for logs
    masked_pw = '*' * len(password)
    return "password_check", f"Input: {masked_pw} | Result: {strength}"

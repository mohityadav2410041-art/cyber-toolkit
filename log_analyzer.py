import re
import os
from collections import defaultdict
from utils import print_success, print_warning, print_error, print_info

def analyze_logs(filepath):
    if not os.path.exists(filepath):
        print_error(f"File not found: {filepath}")
        return "File not found", "Error"

    suspicious_ips = defaultdict(int)
    failed_logins = 0
    total_lines = 0

    # Common regex patterns for log analysis
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
    failed_pattern = re.compile(r'(failed|invalid|error|401|403|404)', re.IGNORECASE)

    try:
        with open(filepath, 'r') as file:
            for line in file:
                total_lines += 1
                if failed_pattern.search(line):
                    failed_logins += 1
                    ips = ip_pattern.findall(line)
                    for ip in ips:
                        suspicious_ips[ip] += 1
    except Exception as e:
        print_error(f"Could not read file: {e}")
        return "Read Error", "Error"

    print_info(f"Total lines analyzed: {total_lines}")
    print_info(f"Total failed/error events found: {failed_logins}")

    # Threshold for highlighting
    THRESHOLD = 3
    threat_level = "Low"
    flagged = 0

    if suspicious_ips:
        print("\n[Suspicious Activity Detected]")
        for ip, count in suspicious_ips.items():
            if count >= THRESHOLD:
                print_error(f"High risk: IP {ip} -> {count} failed attempts!")
                threat_level = "High"
                flagged += 1
            else:
                print_warning(f"Warning: IP {ip} -> {count} failed attempts")
    else:
        print_success("No suspicious repeated IPs found.")

    if threat_level == "High":
        print_error(f"\nOVERALL THREAT LEVEL: {threat_level} ({flagged} IPs exceed threshold)")
    elif failed_logins > 0:
        threat_level = "Medium"
        print_warning(f"\nOVERALL THREAT LEVEL: {threat_level}")
    else:
        print_success(f"\nOVERALL THREAT LEVEL: {threat_level}")

    summary = f"File: {filepath} | Threat: {threat_level} | Suspicious IPs: {flagged}"
    return summary, threat_level

def run_log_analyzer():
    filepath = input("Enter path to log file (e.g., sample.log): ")
    summary, _ = analyze_logs(filepath)
    return filepath, summary

import requests
from urllib.parse import urlparse
from utils import print_success, print_warning, print_error, print_info

def check_security_headers(url):
    print_info(f"Scanning headers for: {url}")
    try:
        response = requests.get(url, timeout=5)
        headers = response.headers
        
        security_headers = {
            'X-Frame-Options': 'Missing (Clickjacking risk)',
            'X-Content-Type-Options': 'Missing (MIME-sniffing risk)',
            'Strict-Transport-Security': 'Missing (Man-in-the-middle risk)',
            'Content-Security-Policy': 'Missing (XSS / Data injection risk)'
        }
        
        score = 4
        issues = []
        for header, msg in security_headers.items():
            if header not in headers:
                print_warning(f"[-] {header}: {msg}")
                issues.append(header)
                score -= 1
            else:
                print_success(f"[+] {header}: Present")
                
        return score, issues
    except requests.exceptions.RequestException as e:
        print_error(f"Error connecting to URL: {e}")
        return -1, ["Connection Error"]

def check_basic_sqli(url):
    # Very basic, harmless test by appending an apostrophe if there's a query param
    if "?" in url:
        test_url = url + "'"
        try:
            print_info("Testing for basic SQLi vulnerability...")
            response = requests.get(test_url, timeout=5)
            # Common SQL error strings
            sql_errors = ["syntax error", "mysql_fetch", "sqlite3", "ora-"]
            for err in sql_errors:
                if err.lower() in response.text.lower():
                    print_error("Potential SQL Injection detected!")
                    return True
            print_success("No basic SQLi detected.")
            return False
        except:
            return False
    else:
        print_info("No query parameters found for SQLi testing.")
        return False

def run_vuln_scanner():
    url = input("Enter target URL (e.g., http://example.com): ")
    if not url.startswith("http"):
        url = "http://" + url
        
    score, issues = check_security_headers(url)
    sqli_found = check_basic_sqli(url)
    
    if score == -1:
        return url, "Scan failed"
        
    threat_level = "Low"
    if sqli_found or score <= 1:
        threat_level = "High"
    elif score <= 3:
        threat_level = "Medium"
        
    summary = f"Headers missing: {len(issues)} | SQLi: {'Yes' if sqli_found else 'No'} | Threat: {threat_level}"
    return url, summary

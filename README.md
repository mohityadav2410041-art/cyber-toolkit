# 🛡️ CyberToolkit — Python Cyber Security Toolkit

A modular, command-line cybersecurity toolkit built in Python. CyberToolkit bundles four essential security tools into one authenticated, menu-driven interface with persistent scan history — designed for learning offensive and defensive security concepts in a controlled environment.

> ⚠️ **Legal & Ethical Notice:** These tools must only be used on systems and networks you own or have **explicit written permission** to test. Unauthorized port scanning, vulnerability probing, or log analysis of systems you do not control may be illegal under laws such as the Computer Fraud and Abuse Act (CFAA) and equivalents worldwide. Always operate in isolated lab environments or against intentionally vulnerable targets (e.g., Metasploitable, DVWA, TryHackMe, HackTheBox).

---

## Tools Included

| # | Tool | Description |
|---|------|-------------|
| 1 | **Port Scanner** | Multi-threaded TCP port scanner with quick (15 common ports) and full (1–1024) modes |
| 2 | **Password Strength Checker** | Scores passwords across 6 criteria; input is hidden via `getpass` and masked in logs |
| 3 | **Log Analyzer** | Parses server/auth logs for failed logins and flags suspicious IPs above a threshold |
| 4 | **Vulnerability Scanner** | Checks HTTP security headers and probes for basic SQL injection indicators |

---

## Features

- ✅ Login-gated CLI with 3-attempt lockout (SQLite-backed user auth)
- ✅ Colourised terminal output with distinct success / warning / error / info levels
- ✅ Persistent scan history stored in SQLite (`scans.db`)
- ✅ Multi-threaded port scanning (20 concurrent threads)
- ✅ Service name resolution for 15 well-known ports
- ✅ Log analysis with per-IP failed-attempt counting and threat level rating
- ✅ HTTP security header audit (CSP, HSTS, X-Frame-Options, X-Content-Type-Options)
- ✅ Basic SQL injection probe on URLs with query parameters
- ✅ Password input always hidden and masked before saving to history
- ✅ Sample log file included for immediate testing

---

## Project Structure

```
cybertoolkit/
├── main.py               # Entry point: login flow and main menu
├── port_scanner.py       # Multi-threaded TCP port scanner
├── password_checker.py   # Password strength evaluator
├── log_analyzer.py       # Auth/server log parser and threat rater
├── vuln_scanner.py       # HTTP header auditor + basic SQLi probe
├── db_handler.py         # SQLite init, auth, scan history CRUD
├── utils.py              # Colourised print helpers and ASCII banner
├── requirements.txt      # Python dependencies
├── sample.log            # Example log file for the log analyzer
└── scans.db              # Auto-created SQLite database (gitignore recommended)
```

---

## Getting Started

### Prerequisites

- Python 3.x
- pip

### Installation

Clone the repository:

```bash
git clone https://github.com/mohityadav2410041-art/cyber-toolkit.git
cd cyber toolkit
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Running the Toolkit

```bash
python main.py
```

### Default Login

```
Username: admin
Password: admin123
```

> **Security note:** Change the default password before sharing or deploying this project. The password hash is stored in `scans.db` using SHA-256.

---

## Tool Details

### 1 — Port Scanner

Resolves the target hostname to an IP and scans ports using 20 concurrent threads.

- **Quick mode:** Scans 15 common ports (FTP, SSH, HTTP, HTTPS, MySQL, RDP, etc.)
- **Full mode:** Scans all ports 1–1024

```
Enter target IP or Domain (e.g., scanme.nmap.org): scanme.nmap.org
1) Quick Scan (Common Ports)
2) Full Scan (Ports 1-1024)
Select mode (1/2): 1

[*] Starting scan on 45.33.32.156 (scanme.nmap.org)
[+] Port 22 is OPEN    Service: SSH
[+] Port 80 is OPEN    Service: HTTP
[*] Scan completed.
```

> Only scan hosts you own or have explicit permission to test. `scanme.nmap.org` is a public target maintained by the Nmap project for exactly this purpose.

---

### 2 — Password Strength Checker

Evaluates passwords across 6 weighted criteria and returns a score and improvement tips. Input is captured silently via `getpass` and never stored in plaintext.

| Criterion | Points |
|---|---|
| Length ≥ 12 characters | 2 |
| Length ≥ 8 characters | 1 |
| Uppercase letter (A–Z) | 1 |
| Lowercase letter (a–z) | 1 |
| Number (0–9) | 1 |
| Special character (`@$!%*?&_#`) | 1 |

| Score | Strength |
|---|---|
| 5–6 | Strong |
| 3–4 | Medium |
| 0–2 | Weak |

---

### 3 — Log Analyzer

Parses any plaintext log file (SSH auth logs, Nginx access logs, etc.) and counts failed/error events per IP address. IPs exceeding 3 failures are flagged as high risk.

```
Enter path to log file: sample.log

[*] Total lines analyzed: 12
[*] Total failed/error events found: 9

[Suspicious Activity Detected]
[-] High risk: IP 10.0.0.5    -> 3 failed attempts!
[-] High risk: IP 192.168.1.100 -> 5 failed attempts!

OVERALL THREAT LEVEL: High (2 IPs exceed threshold)
```

A `sample.log` file is included in the repo to test this immediately.

---

### 4 — Vulnerability Scanner

Audits an HTTP/HTTPS target for missing security headers and a basic SQL injection indicator.

**Headers checked:**

| Header | Risk if Missing |
|---|---|
| `X-Frame-Options` | Clickjacking |
| `X-Content-Type-Options` | MIME-sniffing |
| `Strict-Transport-Security` | Man-in-the-middle |
| `Content-Security-Policy` | XSS / data injection |

**SQLi probe:** Appends `'` to any URL with query parameters and checks the response body for common database error strings. This is a passive, non-destructive indicator test only.

---

## Scan History

All tool runs are automatically saved to `scans.db`. View the 10 most recent scans from the main menu under **"View Scan History"**:

```
--- Recent Scans ---
[2024-11-01 10:45:12] Port Scanner     -> scanme.nmap.org
[2024-11-01 10:43:01] Log Analyzer     -> sample.log
[2024-11-01 10:41:55] Password Checker -> password_check
--------------------
```

---

## Configuration

| Setting | File | Default | Description |
|---|---|---|---|
| `THRESHOLD` | `log_analyzer.py` | `3` | Min failed attempts before flagging an IP as high risk |
| `RATE_LIMIT` (threads) | `port_scanner.py` | `20` | Concurrent threads for port scanning |
| Timeout per port | `port_scanner.py` | `0.5s` | Socket connection timeout |
| Default credentials | `db_handler.py` | `admin / admin123` | Initial admin user seeded on first run |

---

## Limitations

- Port scanner uses TCP connect — SYN/stealth scanning requires raw sockets and root privileges (not implemented).
- SQLi probe only checks for error-based indicators — it does not perform blind or time-based injection testing.
- Authentication uses SHA-256 without salting — do not use for production user management.
- Rate limiter and thread count are fixed at runtime; no config file support yet.
- The vulnerability scanner does not support authenticated sessions or cookie-based targets.

---

## Recommended Practice Targets

| Target | Use |
|---|---|
| `scanme.nmap.org` | Port scanning (officially sanctioned) |
| [DVWA](https://github.com/digininja/DVWA) | Web vulnerability scanning (run locally) |
| [Metasploitable](https://sourceforge.net/projects/metasploitable/) | Full network/service testing (run in VM) |
| `sample.log` (included) | Log analysis (no setup needed) |

---

## License

This project is open source and available under the [MIT License](LICENSE).

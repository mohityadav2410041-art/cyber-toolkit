import socket
import threading
from queue import Queue
from utils import print_success, print_info, print_error

# Common ports dictionary
COMMON_PORTS = {
    21: 'FTP',
    22: 'SSH',
    23: 'Telnet',
    25: 'SMTP',
    53: 'DNS',
    80: 'HTTP',
    110: 'POP3',
    135: 'RPC',
    139: 'NetBIOS',
    143: 'IMAP',
    443: 'HTTPS',
    445: 'SMB',
    3306: 'MySQL',
    3389: 'RDP',
    8080: 'HTTP-Proxy'
}

class PortScanner:
    def __init__(self, target):
        self.target = target
        try:
            self.ip = socket.gethostbyname(target)
        except socket.gaierror:
            self.ip = None
        self.open_ports = []
        self.queue = Queue()

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((self.ip, port))
            if result == 0:
                service = COMMON_PORTS.get(port, 'Unknown')
                self.open_ports.append((port, service))
                print_success(f"Port {port} is OPEN\t\tService: {service}")
            sock.close()
        except:
            pass

    def thread_worker(self):
        while not self.queue.empty():
            port = self.queue.get()
            self.scan_port(port)
            self.queue.task_done()

    def run(self, mode="quick"):
        if not self.ip:
            print_error(f"Cannot resolve target: {self.target}")
            return "Failed to resolve target"
        
        print_info(f"Starting scan on {self.ip} ({self.target})")
        
        if mode == "quick":
            ports_to_scan = COMMON_PORTS.keys()
            print_info(f"Mode: Quick Scan ({len(ports_to_scan)} common ports)")
        else:
            ports_to_scan = range(1, 1025) # Scanning up to 1024 for full
            print_info("Mode: Full Scan (ports 1-1024)")

        for port in ports_to_scan:
            self.queue.put(port)

        thread_list = []
        for _ in range(20): # 20 threads
            thread = threading.Thread(target=self.thread_worker)
            thread_list.append(thread)
            thread.start()

        for thread in thread_list:
            thread.join()

        result_str = f"Target: {self.ip} | Open Ports: {len(self.open_ports)}"
        print_info("Scan completed.")
        return result_str

def run_port_scanner():
    target = input("Enter target IP or Domain (e.g., scanme.nmap.org): ")
    print("1) Quick Scan (Common Ports)")
    print("2) Full Scan (Ports 1-1024)")
    choice = input("Select mode (1/2): ")
    mode = "quick" if choice == "1" else "full"
    
    scanner = PortScanner(target)
    result = scanner.run(mode=mode)
    return target, result

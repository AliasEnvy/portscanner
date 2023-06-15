#!/usr/bin/env python3
"""
Simple port scanner for network security analysis
"""

import socket
import sys
from threading import Thread
from queue import Queue

# Common ports to scan
PORTS = [20, 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 
         443, 445, 3306, 3389, 5432, 8080, 8443]

# Port descriptions
PORT_SERVICES = {
    20: "FTP Data",
    21: "FTP Control",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "MSRPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt"
}

open_ports = []
q = Queue()

def scan_port(target, port):
    """Attempt to connect to a port"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        sock.close()
        
        if result == 0:
            service = PORT_SERVICES.get(port, "Unknown")
            open_ports.append((port, service))
    except:
        pass

def worker(target):
    """Thread worker function"""
    while not q.empty():
        port = q.get()
        scan_port(target, port)
        q.task_done()

def main():
    if len(sys.argv) != 2:
        print("Usage: python portscanner.py <target>")
        print("Example: python portscanner.py 192.168.1.1")
        sys.exit(1)
    
    target = sys.argv[1]
    
    print(f"\n{'='*50}")
    print(f"Scanning Target: {target}")
    print(f"{'='*50}\n")
    
    # Add ports to queue
    for port in PORTS:
        q.put(port)
    
    # Create threads
    threads = []
    for _ in range(20):
        t = Thread(target=worker, args=(target,))
        t.daemon = True
        t.start()
        threads.append(t)
    
    # Wait for completion
    q.join()
    
    # Display results
    if open_ports:
        print("Open Ports Found:\n")
        for port, service in sorted(open_ports):
            print(f"  Port {port:5d}  ->  {service}")
        print(f"\nTotal: {len(open_ports)} open ports")
    else:
        print("No open ports found")
    
    print()

if __name__ == "__main__":
    main()

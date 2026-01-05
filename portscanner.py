import socket
import sys
from threading import Thread

ports = [20,21,22,23,25,53,80,110,135,139,143,443,445,3306,3389,5432,8080,8443]
open_ports = []

def scan(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)
    result = s.connect_ex((target,port))
    if result == 0:
        open_ports.append(port)
    s.close()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python portscanner.py <target>")
        sys.exit()
    
    target = sys.argv[1]
    print(f"\nScanning {target}...\n")
    
    threads = []
    for port in ports:
        t = Thread(target=scan, args=(target,port))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    
    if open_ports:
        print("Open ports:")
        for p in sorted(open_ports):
            print(f"  {p}")
    else:
        print("No open ports found")
    
    print("\nDone")

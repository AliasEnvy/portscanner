import socket
import sys

ports = [20,21,22,23,25,53,80,110,135,139,143,443,445,3306,3389,5432,8080,8443]

def scan(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)
    result = s.connect_ex((target,port))
    s.close()
    return result == 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python portscanner.py <target>")
        sys.exit()
    
    target = sys.argv[1]
    print(f"\nScanning {target}...\n")
    
    for port in ports:
        if scan(target, port):
            print(f"[+] Port {port} open")
    
    print("\nDone")

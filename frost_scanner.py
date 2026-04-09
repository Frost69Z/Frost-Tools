#!/usr/bin/env python3
import socket
import concurrent.futures
import sys
from datetime import datetime

GREEN = '\033[32m'
RESET = '\033[0m'
CYAN = '\033[36m'
YELLOW = '\033[33m'

def print_banner():
    print(f"""{CYAN}
    ███████╗██████╗  ██████╗ ███████╗████████╗
    ██╔════╝██╔══██╗██╔═══██╗██╔════╝╚══██╔══╝
    █████╗  ██████╔╝██║   ██║███████╗   ██║   
    ██╔══╝  ██╔══██╗██║   ██║╚════██║   ██║   
    ██║     ██║  ██║╚██████╔╝███████║   ██║   
    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   
       ADVANCED THREADED SCANNER v2.0
    {RESET}""")

def grab_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(1)
        s.connect((ip, port))
        s.send(b'Hello\r\n') 
        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
        s.close()
        return banner
    except:
        return None

def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) 
        
        if s.connect_ex((ip, port)) == 0:
            banner = grab_banner(ip, port)
            if banner:
                clean_banner = banner.replace('\n', ' ').replace('\r', '')[:60]
                print(f"[{GREEN}+{RESET}] Port {port:5} | {GREEN}OPEN{RESET} | Service: {YELLOW}{clean_banner}{RESET}")
            else:
                print(f"[{GREEN}+{RESET}] Port {port:5} | {GREEN}OPEN{RESET}")
        s.close()
    except:
        pass

def main():
    print_banner()
    if len(sys.argv) == 2:
        target = sys.argv[1]
    else:
        print(f"Usage: python3 {sys.argv[0]} <TARGET_IP>")
        sys.exit()

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[-] Error: Could not resolve hostname.")
        sys.exit()

    print("-" * 60)
    print(f"[*] Scanning target : {target_ip}")
    print(f"[*] Start time      : {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 60)

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
            for port in range(1, 1025):
                executor.submit(scan_port, target_ip, port)
    except KeyboardInterrupt:
        print("\n[-] Scan manually interrupted.")
        sys.exit()

    print("-" * 60)
    print("[*] Scan finished.")

if __name__ == "__main__":
    main()
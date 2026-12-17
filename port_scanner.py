#!/usr/bin/env python3
"""
Simple Port Scanner - Network Security Awareness Tool
Detects open and closed ports on a target system.
Built with pure Python sockets (no external tools required).
"""

import socket
import threading
from datetime import datetime
from queue import Queue

# ANSI colors for a clean terminal output (works without extra installs)
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Common ports with their typical service names
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS",
    445: "SMB", 3306: "MySQL", 3389: "RDP", 8080: "HTTP-Proxy"
}

open_ports = []
print_lock = threading.Lock()


def scan_port(target, port, queue):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            with print_lock:
                print(f"{GREEN}[OPEN]{RESET}   Port {port:<6} {CYAN}{service}{RESET}")
            open_ports.append((port, service))
        sock.close()
    except socket.error:
        pass
    finally:
        queue.task_done()


def banner(target, start_port, end_port):
    print(f"{BOLD}{CYAN}{'=' * 55}{RESET}")
    print(f"{BOLD}{CYAN}         SIMPLE PORT SCANNER - EDUCATIONAL TOOL{RESET}")
    print(f"{BOLD}{CYAN}{'=' * 55}{RESET}")
    print(f"{YELLOW}Target      :{RESET} {target}")
    print(f"{YELLOW}Port Range  :{RESET} {start_port}-{end_port}")
    print(f"{YELLOW}Started at  :{RESET} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{CYAN}{'-' * 55}{RESET}\n")


def main():
    print(f"{BOLD}Enter target to scan (use 127.0.0.1 for your own machine){RESET}")
    target_input = input("Target (hostname or IP): ").strip() or "127.0.0.1"

    try:
        target = socket.gethostbyname(target_input)
    except socket.gaierror:
        print(f"{RED}Error: Could not resolve hostname.{RESET}")
        return

    start_port = int(input("Start port (default 1): ") or 1)
    end_port = int(input("End port (default 1024): ") or 1024)

    banner(target, start_port, end_port)
    start_time = datetime.now()

    queue = Queue()
    for port in range(start_port, end_port + 1):
        queue.put(port)

    def worker():
        while not queue.empty():
            try:
                port = queue.get_nowait()
            except Exception:
                return
            scan_port(target, port, queue)

    threads = []
    for _ in range(100):  # 100 concurrent threads for speed
        t = threading.Thread(target=worker)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    duration = (datetime.now() - start_time).total_seconds()

    print(f"\n{CYAN}{'-' * 55}{RESET}")
    print(f"{BOLD}Scan completed in {duration:.2f} seconds{RESET}")
    print(f"{BOLD}Total open ports found: {GREEN}{len(open_ports)}{RESET}")
    if open_ports:
        print(f"\n{BOLD}{YELLOW}Summary of Open Ports:{RESET}")
        for port, service in sorted(open_ports):
            print(f"  {GREEN}•{RESET} Port {port} -> {service}")
    else:
        print(f"{RED}No open ports found in the given range.{RESET}")
    print(f"{CYAN}{'=' * 55}{RESET}")


if __name__ == "__main__":
    main()
#!/usr/bin/env python3

import socket
from common_ports import common_ports

def get_open_ports(target, port_range, verbose=False):
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        return "Error: Invalid hostname"
    
    open_ports = []
    for port in range(port_range[0], port_range[1] + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        try:
            sock.connect((ip, port))
            open_ports.append(port)
        except:
            pass
        sock.close()
    
    if verbose:
        result = f"Open ports for {target} ({ip})\nPORT     SERVICE\n"
        for port in open_ports:
            service = common_ports.get(port, "unknown")
            result += f"{port:<9}{service}\n"
        return result.rstrip()
    else:
        return open_ports

if __name__ == "__main__":
    # For command line usage, but not required for the project
    import sys
    if len(sys.argv) != 4:
        print("Usage: python port_scanner.py <ip> <start_port> <end_port>")
        sys.exit(1)
    
    ip = sys.argv[1]
    start_port = int(sys.argv[2])
    end_port = int(sys.argv[3])
    
    open_ports = get_open_ports(ip, [start_port, end_port])
    for port in open_ports:
        print(f"Port {port} is open")
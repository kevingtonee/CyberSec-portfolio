#!/usr/bin/env python3
import nmap
import sys

def scan_network(target):
    nm = nmap.PortScanner()
    
    print(f"[*] Starting deep scan on {target}... Please wait (this may take a minute).")
    
    # -sn is ping scan, -sV is version detection, -T4 makes it faster
    try:
        nm.scan(hosts=target, arguments='-sV -T4')
    except Exception as e:
        print(f"[!] Error during scan: {e}")
        return

    for host in nm.all_hosts():
        print(f"\n=========================================")
        print(f"[+] Host: {host}")
        print(f"    State: {nm[host].state()}")
        
        # Get MAC and Vendor
        if 'mac' in nm[host]['addresses']:
            mac = nm[host]['addresses']['mac']
            vendor = nm[host]['vendor'].get(mac, 'Unknown Vendor')
            print(f"    MAC:   {mac}")
            print(f"    Vendor: {vendor}")
        
        # Get Open Ports
        print(f"    Open Ports:")
        for proto in nm[host].all_protocols():
            lport = nm[host][proto].keys()
            for port in sorted(lport):
                state = nm[host][proto][port]['state']
                service = nm[host][proto][port]['name']
                version = nm[host][proto][port]['version']
                print(f"      - {port}/{proto} ({service}): {state} {version}")
        print(f"=========================================")

if __name__ == "__main__":
    # Better argument handling
    if len(sys.argv) < 2:
        print("[!] Usage: sudo python3 network_scanner.py <target_subnet>")
        print("[i] Example: sudo python3 network_scanner.py 192.168.100.0/24")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    scan_network(target_ip)

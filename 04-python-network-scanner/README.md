# Automated Network Reconnaissance Tool (Python)

## 🎯 Objective
To build a Python script that automates the process of mapping a local network, identifying device vendors via MAC address OSINT, and scanning for open ports and running services.

## 🛠️ Tools Used
- Python 3
- `python-nmap` library
- Nmap
- Kali Linux

## 🔍 Methodology & Findings

### 1. Script Logic
- The script accepts a target subnet as a command-line argument (e.g., `192.168.100.0/24`).
- It utilizes the `python-nmap` library to execute an Nmap scan with the `-sV` (version detection) and `-T4` (faster timing) flags.
- It iterates through the discovered hosts and extracts the IP address, MAC address, vendor name, and a list of open ports with their service versions.

### 2. Scan Results (Local Network)
- **Router (192.168.100.1 - Huawei):** Identified open ports 53 (DNS), 80 (HTTP), and 49152 (UPnP). The presence of UPnP is a notable security risk.
- **IP Camera (192.168.100.41 - Dahua):** Identified open ports 80 (HTTP web interface) and 554 (RTSP video stream). All other ports are filtered.
- **Mobile Devices (Tecno, Unknown Vendors):** No open ports detected, demonstrating the default firewall behavior of modern smartphones and MAC randomization.

## 🧠 Security Implications & Lessons Learned
- **Automation is Powerful:** A task that takes minutes manually can be completed in seconds with a well-written script.
- **UPnP Vulnerabilities:** The open UPnP port on the router is a common attack vector for malware to bypass firewalls.
- **Device Hardening:** The camera only exposes the bare minimum ports required to function (HTTP for login, RTSP for video). This minimizes the attack surface.
- **MAC Randomization:** The "Unknown Vendor" devices highlight the effectiveness of MAC randomization in preserving user privacy on local networks.

## 🚀 Next Steps
- Integrate DNS enumeration (using `dig` or `nslookup`) into the script.
- Add the ability to export the scan results to a JSON file for reporting.

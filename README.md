# Local Network Reconnaissance - Day 1

## 🎯 Objective
To map the local network, identify active hosts, determine the default gateway, and perform OSINT on discovered MAC addresses to identify device manufacturers.

## 🛠️ Tools & Environment
- **OS:** Kali Linux
- **Commands:** `ip a`, `ip route`, `ping`, `arp-scan`
- **OSINT:** MAC address lookup (maclookup.app)

## 🔍 Methodology & Findings

### 1. Network Identification
- **Local IP:** `192.168.1.11/24`
- **Default Gateway:** `192.168.1.1`

### 2. Gateway Analysis
- **Ping Test:** A ping to `192.168.1.1` resulted in **100% packet loss**. 
- **Analysis:** This indicates the ISP router is configured to drop ICMP (Ping) requests, a common security measure. Absence of a ping reply does not mean the host is offline.
- **MAC Lookup:** The gateway MAC is `1c:60:d2:b9:ad:18`. OSINT lookup revealed the vendor is **Fiberhome Telecommunication Technologies**, a common ISP-provided router manufacturer.

### 3. Network Scanning
- Running `arp-scan` successfully bypassed the ICMP block and discovered 4 active hosts, as ARP requests cannot be silently dropped by the router.
- **Anomaly Detected:** Duplicate (`DUP`) MAC addresses were found on IPs `192.168.1.7` and `192.168.1.8`.
  - MAC `80:e8:2c:b0:0e:a8` (Vendor: **Hewlett Packard**)
  - MAC `58:a0:23:e5:36:25` (Vendor: **Intel Corporate**)
- **Analysis:** This is likely caused by a Wi-Fi extender or mesh network bridging the connections, causing the router's ARP table to receive conflicting replies from the same physical hardware.

## 🧠 Security Implications & Lessons Learned
- **ARP vs. ICMP:** Attackers and defenders cannot rely on ping. ARP scanning is a more reliable method for local host discovery.
- **MAC Randomization:** One host (`192.168.1.9`) showed a "locally administered" MAC. This is a privacy feature used by modern phones/laptops to prevent tracking.
- **Topology Awareness:** Understanding that duplicate MACs can indicate a misconfigured extender (or a potential ARP spoofing/MITM attack in a different context) is crucial for a SOC Analyst.

## 🚀 Next Steps
- Learn TCP/IP routing using `traceroute`.
- Investigate TCP/UDP ports using `nmap`.# CyberSec-portfolio

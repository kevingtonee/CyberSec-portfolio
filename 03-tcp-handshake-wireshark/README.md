# TCP 3-Way Handshake Analysis

## 🎯 Objective
To capture and analyze the TCP 3-Way Handshake process using Wireshark, demonstrating how reliable connections are established at Layer 4 (Transport Layer).

## 🛠️ Tools Used
- Wireshark
- `curl`
- Kali Linux

## 🔍 Methodology & Findings

### 1. Generating Traffic
- Started a packet capture on interface `wlan0`.
- Used `curl -I http://example.com` to generate unencrypted HTTP traffic (which operates on TCP port 80).

### 2. Capturing the Handshake
- Applied the filter `tcp.port == 80` to isolate the web traffic.
- Identified the three distinct packets that establish a TCP connection:
  1. **SYN:** Client (`192.168.100.3`) sends a Synchronization packet to the server (`104.20.23.154`) on port 80 from a random high port (44148).
  2. **SYN-ACK:** Server acknowledges the request and synchronizes back.
  3. **ACK:** Client acknowledges the server's response.
- **Result:** Connection established, followed immediately by the HTTP `GET` request and the server's `200 OK` response.

### 3. Anomaly Observation
- An earlier attempt to connect to `neverssl.com` resulted in multiple `[TCP Retransmission]` errors. This demonstrated what happens when the server or a firewall drops the initial SYN packet, preventing the handshake from completing.

## 🧠 Security Implications & Lessons Learned
- **Connection Reliability:** TCP guarantees delivery by requiring this handshake before any data (like HTTP) is sent.
- **SYN Flood Attacks:** Attackers exploit this process by sending thousands of SYN packets but never completing the final ACK, causing the server's connection table to fill up (Denial of Service).
- **Firewall Behavior:** Dropping a SYN packet silently is how firewalls filter ports, which explains why previous Nmap scans showed ports as "filtered."

## 🚀 Next Steps
- Investigate UDP traffic (which has no handshake).
- Learn to use Wireshark to follow TCP streams.

# OSI Model and Wireshark Packet Analysis

## 🎯 Objective
To understand the OSI model and the TCP/IP model, and to use Wireshark to capture and analyze live network traffic at different layers.

## 🛠️ Tools Used
- Wireshark
- `ping`
- `curl`
- Kali Linux

## 🔍 Methodology & Findings

### 1. Layer 2 (Data Link) Analysis
- Generated ICMP traffic using `ping -c 4 8.8.8.8`.
- Captured packets in Wireshark on interface `wlan0`.
- **Finding:** The Destination MAC address for the ICMP request was the local router (Fiberhome), not Google.
- **Analysis:** This proves that MAC addresses are only used for local delivery (hop-to-hop). The router strips the Layer 2 header and routes the Layer 3 IP address to the internet.

### 2. Layer 7 (Application) Analysis
- Generated HTTP traffic using `curl http://example.com`.
- Captured packets in Wireshark using the `http` display filter.
- **Finding:** Captured a `GET / HTTP/1.1` request with the header `Host: example.com`.
- **Analysis:** This demonstrates how the browser (or curl) formats a request at the application layer to ask for a specific web page from a server.

## 🧠 Security Implications & Lessons Learned
- **Encapsulation:** Data is wrapped in headers at each layer as it goes down the OSI stack, and unwrapped as it goes up.
- **Filtering is Power:** Wireshark's display filters (e.g., `http`, `icmp`) are essential for finding specific traffic in a sea of noise.
- **Layer 7 is Visible:** Unencrypted HTTP traffic reveals exactly what a user is requesting. This is why HTTPS (encrypted Layer 7) is mandatory for modern websites.

## 🚀 Next Steps
- Learn about TCP vs. UDP (Layer 4).
- Investigate how to capture a 3-way handshake.

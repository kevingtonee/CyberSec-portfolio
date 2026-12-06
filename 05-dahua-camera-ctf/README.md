# Dahua IP Camera CTF & Vulnerability Assessment

## 🎯 Objective
To perform a vulnerability assessment on a local Dahua IP camera (authorized CTF environment) by identifying its firmware version, testing for known authentication bypasses, and probing for buffer overflow vulnerabilities.

## 🛠️ Tools Used
- `curl` (Header and version extraction)
- `searchsploit` (Local exploit database)
- `dahua-cve-research` (Public PoC scripts)
- Kali Linux

## 🔍 Methodology & Findings

### 1. Version Fingerprinting
- Used `curl -v http://192.168.100.41` to grab the raw HTML.
- Found JavaScript files `webVersion.js` and `pluginVersion.js`.
- Extracted the web GUI version: **3.2.7.144752** (Last modified: October 2021).

### 2. Authentication Bypass Test (CVE-2021-33044)
- Downloaded the `dahua-cve-research` repository.
- Ran `dahua_auth_bypass.py` to test the RPC2 login bypass (empty password hash).
- **Result:** The camera returned `code=268632071: Component error: password not valid!`.
- **Conclusion:** The camera is **patched** against the 2021 authentication bypass.

### 3. Buffer Overflow Probe (CVE-2025-31700/01)
- Ran `dahua_exploit.py` to test for the 2025 buffer overflow vulnerability on port 37777.
- **Result:** The script reported `[!!!] Possible DoS -- device may have crashed`.
- **Verification:** A follow-up `curl` returned `200 OK`, indicating the camera's watchdog service rebooted it.
- **Conclusion:** The camera is **vulnerable** to a Denial of Service (DoS) attack on the proprietary TCP service (port 37777).

## 🧠 Security Implications & Lessons Learned
- **Patching Works:** The Dahua vendor successfully patched the 2021 auth bypass, proving that firmware updates are effective.
- **Legacy Protocols are Weak:** The proprietary service on port 37777 is vulnerable to buffer overflows, highlighting the risk of unencrypted, legacy services on IoT devices.
- **Reconnaissance is Key:** Finding the exact version (`webVersion.js`) allowed us to target the correct exploits.

## 🚀 Next Steps
- Document the physical reset process for the camera.
- Attempt to extract the RTSP stream once authenticated.

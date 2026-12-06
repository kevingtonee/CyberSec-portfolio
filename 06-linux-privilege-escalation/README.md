# Linux Privilege Escalation: SUID Binaries

## 🎯 Objective
To understand how SUID (Set Owner User ID) binaries work, how they can be abused for privilege escalation, and how modern Linux systems defend against these attacks.

## 🛠️ Tools & Environment
- Kali Linux
- Bash
- `find`, `ls`, `id`

## 🔍 Methodology & Findings

### 1. Creating a Vulnerable SUID Binary
- Copied `/bin/bash` to `/tmp/rootbash`.
- Changed ownership to `root:root` and set the SUID bit (`chmod +s`).
- **Result:** Attempting to run `/tmp/rootbash -p` failed. The shell dropped privileges to `uid=1000(jay)`.
- **Analysis:** Modern Bash is hardened against SUID abuse. It detects the mismatch between real and effective user IDs and refuses to grant root access.

### 2. Exploiting `find` via SUID
- Copied `/usr/bin/find` to `/tmp/rootfind`, set ownership to `root:root` and the SUID bit.
- Attempted to use `find`'s `-exec` flag to spawn a root shell (`/bin/sh -p`).
- **Result:** Failed. The shell still ran as `uid=1000(jay)`.
- **Analysis:** AppArmor (a Linux security module) profiles blocked the SUID binary from executing a shell with elevated privileges, even though the file itself had the SUID bit set.

### 3. System Enumeration
- Used `find / -perm -4000 -type f 2>/dev/null` to list all SUID binaries on the system.
- **Finding:** Identified standard SUID binaries (`passwd`, `sudo`, `mount`) and potential targets (`pkexec`).
- **Analysis:** `pkexec` is vulnerable to CVE-2021-4034 (PwnKit), a high-severity local privilege escalation vulnerability.

## 🧠 Security Implications & Lessons Learned
- **Defense in Depth:** SUID binaries are not a guaranteed path to root. Modern Linux uses AppArmor and shell hardening to mitigate abuse.
- **Enumeration is Key:** The first step in privilege escalation is always enumeration (`find / -perm -4000`). You cannot exploit what you do not know exists.
- **Patching Matters:** The presence of `pkexec` means the system is potentially vulnerable to PwnKit if not patched. This highlights the importance of keeping systems updated.

## 🚀 Next Steps
- Learn about `pkexec` and CVE-2021-4034 (PwnKit).
- Explore other privilege escalation vectors: cron jobs, kernel exploits, and misconfigured services.

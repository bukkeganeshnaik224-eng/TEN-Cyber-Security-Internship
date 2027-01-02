# Nmap Scan Analysis

## 1. Objective
Identify active hosts, open ports, running services, and operating systems in the authorized virtual lab.

## 2. Lab Scope
- Scanner: Kali Linux VM
- Target: Ubuntu Target VM
- Network: TEN-LAB (VirtualBox Internal Network)
- Scope: Private lab network only

## 3. Scanning Methods

### Host Discovery
Command: nmap -sn

Purpose: Identify active hosts.

### Port Scanning
Command: nmap -sS -Pn --top-ports 100

Purpose: Identify open TCP ports.

### Service Detection
Command: nmap -sV -Pn

Purpose: Identify running services and versions.

### OS Detection
Command: nmap -O -Pn

Purpose: Attempt to identify the target operating system.

## 4. Results
Actual scan findings will be documented after authorized lab scans.

## 5. Security Recommendations
- Close unnecessary open ports.
- Disable unused services.
- Keep operating systems updated.
- Use firewall rules.
- Restrict access to sensitive services.

## 6. Conclusion
The lab demonstrates basic network reconnaissance using Nmap in an isolated virtual environment.
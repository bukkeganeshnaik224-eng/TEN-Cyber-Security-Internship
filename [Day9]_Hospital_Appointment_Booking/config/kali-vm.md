# Kali Linux Tester VM

## 1. Purpose
Kali Linux is used as the authorized security testing machine in this virtual lab.

## 2. Configuration
- Operating System: Kali Linux
- Virtualization: Oracle VirtualBox
- RAM: 2048 MB (configured)
- Network Adapter 1: NAT
- Network Adapter 2: Internal Network (TEN-LAB)

## 3. Tools
- Nmap: Network discovery and port scanning
- Bash: Automation of scanning scripts
- Python: Supporting measurement scripts

## 4. Responsibilities
- Discover the Ubuntu target VM.
- Identify open TCP ports.
- Detect running services and versions.
- Attempt operating system detection.
- Save genuine scan output for analysis.

## 5. Verification
Record the installed Kali version and actual TEN-LAB IP address after starting the VM.
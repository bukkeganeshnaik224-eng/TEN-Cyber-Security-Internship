# Ubuntu Target VM

## 1. Purpose
Ubuntu is the authorized target machine used for network reconnaissance practice.

## 2. Configuration
- Operating System: Ubuntu Desktop
- Virtualization: Oracle VirtualBox
- RAM: 4096 MB (configured)
- CPUs: 2 (configured)
- Virtual Disk: 30 GB (configured)
- Network Adapter 1: NAT
- Network Adapter 2: Internal Network (TEN-LAB)

## 3. Role
- Act as the target system for Kali Linux.
- Host authorized test services.
- Provide a controlled environment for Nmap scanning.

## 4. Security
- Keep the VM inside the isolated lab network.
- Do not expose unnecessary services.
- Do not use real personal or sensitive data.

## 5. Verification
Record the following after completing Ubuntu installation:
- Ubuntu version
- TEN-LAB IP address
- Running test services
- Installation status
# Offensive Virtual Lab Architecture

## 1. Overview
This project demonstrates network reconnaissance in an isolated VirtualBox environment.

## 2. Architecture

Kali Linux Tester VM
        |
        | Internal Network: TEN-LAB
        |
Ubuntu Target VM

## 3. Components

### Kali Linux
- Performs host discovery.
- Scans TCP ports.
- Identifies services.
- Attempts OS detection.

### Ubuntu Target
- Acts as the authorized target.
- Hosts controlled test services.
- Provides a safe scanning environment.

### VirtualBox
- Runs both virtual machines.
- Provides network isolation.
- Connects both machines through TEN-LAB.

## 4. Workflow
1. Start both virtual machines.
2. Verify TEN-LAB connectivity.
3. Identify the Ubuntu target IP.
4. Run Nmap scripts from Kali.
5. Save scan outputs.
6. Analyze findings.
7. Document security recommendations.

## 5. Safety
All testing must remain within the authorized private virtual lab.
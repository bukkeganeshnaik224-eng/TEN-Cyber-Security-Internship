# VirtualBox Network Configuration

## 1. Lab Environment
This lab uses Oracle VirtualBox to create an isolated cybersecurity testing environment.

## 2. Virtual Machines

### Kali Linux
- Role: Security testing machine
- Purpose: Nmap reconnaissance and network scanning
- Network Adapter 1: NAT
- Network Adapter 2: Internal Network (TEN-LAB)

### Ubuntu Target
- Role: Target machine
- Purpose: Host the test application and provide services for scanning
- Network Adapter 1: NAT
- Network Adapter 2: Internal Network (TEN-LAB)

## 3. Network Isolation
Both VMs use the same VirtualBox Internal Network named TEN-LAB.

The internal network allows communication between the two VMs without exposing the lab target directly to the public network.

## 4. Testing Rules
- Scan only the authorized Ubuntu target.
- Do not scan public IP addresses.
- Keep testing inside the isolated lab.
- Record genuine scan results and screenshots.

## 5. Verification
Record the actual IP addresses of both VMs after configuring the internal network.
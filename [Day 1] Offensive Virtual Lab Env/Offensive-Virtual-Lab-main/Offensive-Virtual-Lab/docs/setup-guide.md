# Setup Guide

## Before you begin

Make sure Kali Linux and Metasploitable 2 are powered off. The vulnerable Metasploitable 2 machine must remain isolated from real networks.

## Create the private segment

1. Select the Kali VM in VMware Workstation.
2. Open **Edit virtual machine settings**.
3. Select **Network Adapter**.
4. Select **LAN Segment**.
5. Create a segment called `CyberLab` and apply the setting.
6. Open the Metasploitable 2 VM settings.
7. Select **Network Adapter** → **LAN Segment** → `CyberLab`.
8. Save both configurations.

## Start and verify

1. Start both VMs.
2. Check the IP configuration inside each guest.
3. Confirm both guest addresses belong to the same private subnet.
4. If either VM has no address, review the guest network configuration. A LAN Segment may require manually configured static addresses or a DHCP service inside the lab.
5. Take snapshots once the baseline setup is working.

Do not switch the vulnerable target to Bridged networking to solve an addressing problem.

# Offensive Virtual Lab Environment – Level 1

A small, isolated cybersecurity practice lab using VMware Workstation, Kali Linux, and Metasploitable 2.

## Objective

Build a sandboxed environment for learning and practicing security testing against a deliberately vulnerable virtual machine that you own and control.

## Current setup

Based on the initial VMware Workstation screenshot:

| Component | Observed status |
|---|---|
| VMware Workstation | Installed |
| Kali Linux VM | Present; powered off in the screenshot |
| Metasploitable 2 VM | Present |
| Kali memory | 4 GB |
| Kali processors | 2 |
| Kali virtual disk | 40 GB |
| Kali network adapter | NAT (shown in the screenshot) |

**Important:** The screenshot shows Kali using NAT. The isolated `CyberLab` LAN Segment described below is the intended configuration, not yet verified as completed. Update this README after you configure and test it.

## Intended lab topology

```text
Windows host
└── VMware Workstation
    └── Private LAN Segment: CyberLab
        ├── Kali Linux          (testing workstation)
        └── Metasploitable 2    (practice target)
```

A VMware LAN Segment keeps the lab VMs on a private virtual network. Do not bridge the vulnerable target to your home, college, workplace, or public network.

## Requirements

- VMware Workstation
- Existing Kali Linux virtual machine
- Existing Metasploitable 2 virtual machine
- Sufficient host memory and disk space

## Setup instructions

1. Shut down both virtual machines if either is running.
2. In VMware Workstation, select the Kali VM and open **Edit virtual machine settings**.
3. Select **Network Adapter**.
4. Choose **LAN Segment** and create a segment named `CyberLab`.
5. Save the Kali VM settings.
6. Repeat the same steps for Metasploitable 2, selecting the **same** `CyberLab` segment.
7. Start both VMs.
8. In each guest OS, inspect its network interface and IP configuration.
9. Confirm both VMs have addresses on the same private subnet before attempting any lab connectivity checks.
10. Take a VMware snapshot of each VM before making experimental changes.

VMware menu wording can vary by version. If your version does not offer LAN Segment, stop and check its documentation rather than choosing Bridged networking as a substitute.

## How to run the lab

1. Open VMware Workstation.
2. Start the Kali Linux VM.
3. Start the Metasploitable 2 VM.
4. Confirm both are attached to `CyberLab`.
5. Perform exercises only against Metasploitable 2 or other systems for which you have explicit authorization.
6. Shut down both VMs when finished.

## Safety rules

- Keep Metasploitable 2 on the isolated lab segment only.
- Do not use Bridged networking for the vulnerable target.
- Do not expose the target VM to the internet or other real networks.
- Use snapshots so you can restore a clean state.
- Do not scan or test systems without permission.

## Project structure

```text
Offensive-Virtual-Lab/
├── README.md
├── docs/
│   ├── setup-guide.md
│   └── network-configuration.md
├── configuration/
│   └── network-config.txt
└── screenshots/
    └── README.md
```

## Evidence to add

After completing the setup, add screenshots showing:
- Kali VM network adapter attached to `CyberLab`
- Metasploitable 2 network adapter attached to `CyberLab`
- Both VMs running
- Guest network configuration confirming private lab addressing

Do not include passwords, private keys, or other secrets in screenshots.

## Project status

- [x] VMware Workstation installed
- [x] Kali Linux VM present
- [x] Metasploitable 2 VM present
- [ ] Create and assign the `CyberLab` LAN Segment to both VMs
- [ ] Verify private network connectivity
- [ ] Create VM snapshots
- [ ] Add setup screenshots

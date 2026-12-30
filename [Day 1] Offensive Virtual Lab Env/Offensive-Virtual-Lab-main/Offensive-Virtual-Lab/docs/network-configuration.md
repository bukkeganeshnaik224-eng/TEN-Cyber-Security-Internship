# Network Configuration

## Intended configuration

| VM | Adapter mode | Segment |
|---|---|---|
| Kali Linux | LAN Segment | CyberLab |
| Metasploitable 2 | LAN Segment | CyberLab |

The initial screenshot showed Kali set to NAT. Change it to `CyberLab` and attach Metasploitable 2 to the same segment before treating the lab as isolated.

## Verification checklist

- [ ] Both VMs are powered off before changing adapter settings.
- [ ] Both adapters show LAN Segment.
- [ ] Both adapters use the exact same segment name: `CyberLab`.
- [ ] Neither VM uses Bridged networking.
- [ ] Both guests have valid addresses on the same private subnet.
- [ ] Only authorized lab systems are tested.

## Address plan

Record the actual addresses assigned inside the guests here after setup:

| VM | Interface | IP address / prefix |
|---|---|---|
| Kali Linux | To be checked | To be recorded |
| Metasploitable 2 | To be checked | To be recorded |

Do not guess or copy addresses from examples. Record the values shown by your own VMs.

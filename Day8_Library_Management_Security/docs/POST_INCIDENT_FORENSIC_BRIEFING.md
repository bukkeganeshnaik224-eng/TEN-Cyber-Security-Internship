# Task 2 — Post-Incident Forensic Briefing
## Scenario: Suspected unauthorised access to the Library Management System

**Classification:** Training scenario  
**System scope:** Application host, SSH access, application logs, database, administrator workstations, backups  
**Purpose:** Preserve evidence, determine scope and impact, recover safely, and prevent recurrence.

## 1. Executive summary template

- Incident ID:
- Date/time detected (include timezone):
- Reporter and detection source:
- Systems/accounts potentially affected:
- Current status: suspected / contained / eradicated / recovered / closed
- Business impact:
- Data confidentiality, integrity, and availability impact:
- Decisions requiring management approval:

Do not state a confirmed breach until evidence supports that conclusion.

## 2. Indicators of compromise (IOCs)

### Identity and SSH
- Successful SSH login from an unfamiliar source or unusual geography/time.
- Repeated failed logins, password-spraying patterns, or unexpected account lockouts.
- New or modified `authorized_keys` entries.
- Unexpected privileged account, sudoers, group, or SSH configuration changes.
- Root login or authentication methods that violate the approved baseline.

### Host and persistence
- Unknown processes, unexpected parent-child process relationships, or unusual resource use.
- New/modified systemd units, cron jobs, startup scripts, or scheduled tasks.
- Unexpected binaries, scripts, web shells, or changes to critical system files.
- Disabled logging, altered timestamps, missing log periods, or unexpected audit-agent stoppage.
- Unexplained outbound connections or listening ports.

### Library application and database
- Unusual login failures or account activity.
- Bulk book/member record reads, exports, updates, or deletions outside normal patterns.
- Privilege changes, unexpected administrator creation, or altered role assignments.
- SQL errors, suspicious input patterns, unexpected schema changes, or database accounts used outside normal hours.
- Integrity mismatches between current data and known-good backups/audit records.

### Network and third-party
- Connections to unfamiliar destinations, unexpected DNS lookups, or new inbound services.
- Firewall, reverse-proxy, VPN, or cloud security-group changes without an approved change.
- Alerts from endpoint detection, identity provider, backup platform, or hosting provider.

An IOC is a lead, not proof by itself. Correlate multiple sources and establish a timeline.

## 3. Immediate response checklist

### First 15–30 minutes
- [ ] Declare an incident and assign an incident commander.
- [ ] Record detection time, timezone, reporter, and initial observations.
- [ ] Preserve volatile evidence where trained staff and policy permit (processes, sessions, network connections).
- [ ] Isolate an affected host from the network when necessary, balancing containment with evidence preservation and service impact.
- [ ] Do not power off, reboot, wipe, or reinstall before considering volatile evidence and approval.
- [ ] Protect unaffected backups and administrative credentials.
- [ ] Start an evidence and action log.

### Containment
- [ ] Disable or suspend suspected compromised accounts using an approved process.
- [ ] Revoke suspicious SSH keys and active sessions after preserving relevant evidence.
- [ ] Restrict network access to known required management/application paths.
- [ ] Block confirmed malicious indicators at appropriate controls.
- [ ] Preserve a clean recovery environment; do not restore into a still-compromised host.
- [ ] Notify management, security, legal/privacy, and service owners according to policy.

## 4. Evidence collection and chain of custody

For each item record:
- Evidence ID and description.
- Source host/device/account and collection location.
- Collector name, role, and contact.
- Date/time in UTC plus original timezone.
- Collection method/tool and version.
- Hash (SHA-256) before transfer and after transfer.
- Storage location, access restrictions, and every transfer/handler.
- Any limitations or actions that may have changed the evidence.

Evidence candidates:
- SSH authentication and system logs.
- Application/API access and error logs.
- Database audit logs, transaction logs, and relevant snapshots.
- Firewall, VPN, DNS, proxy, and cloud audit logs.
- Process, connection, account, service, and scheduled-task inventories.
- Relevant endpoint alerts and administrator workstation telemetry.
- Configuration backups, deployment history, and source-control audit history.

Use approved forensic tooling and write-protected storage where required. Avoid collecting unrelated personal data. Follow organisational retention, privacy, and legal requirements.

## 5. Timeline and analysis

Build a single timeline with:
- Normalised UTC timestamp and original timestamp/timezone.
- Event source and evidence ID.
- Account/process/source/destination.
- Observed action and result.
- Confidence level and analyst notes.

Questions:
1. What was the initial access vector?
2. Which identity or vulnerability was involved?
3. Was privilege escalation observed?
4. Was persistence established?
5. Which library records or personal data were accessed, altered, or removed?
6. Was data exfiltration supported by evidence?
7. Which systems share credentials, keys, or trust relationships?
8. What is the earliest defensible evidence of compromise?
9. What evidence contradicts the initial hypothesis?

Separate facts, hypotheses, and unknowns. Record alternative explanations.

## 6. Eradication and recovery

- [ ] Fix the root cause (patch, configuration correction, credential reset, access-policy change).
- [ ] Rebuild from a trusted image when host integrity cannot be established.
- [ ] Rotate potentially exposed passwords, API tokens, database credentials, and SSH keys.
- [ ] Re-issue unique administrator keys and enforce least privilege.
- [ ] Restore data from a verified clean backup; validate integrity and recovery point.
- [ ] Patch dependencies and remove unused services.
- [ ] Reapply SSH, firewall, logging, and endpoint security baselines.
- [ ] Test application functions, permissions, database consistency, and backup jobs.
- [ ] Monitor heightened alerts before returning to normal operations.

## 7. Defensive improvements

| Area | Preventive control | Detective control |
|---|---|---|
| SSH | Key-only login, no root login, least privilege, MFA where supported | Centralised auth logs, alert on new keys and unusual logins |
| Services | Minimal packages, host firewall, private bindings | Port/service inventory and configuration drift alerts |
| Application | Server-side validation, parameterised queries, role checks | Audit trails for sensitive actions and anomalous access |
| Database | Separate least-privilege accounts, encrypted backups | Query/audit logs and integrity checks |
| Secrets | Secret manager/environment injection, rotation | Secret scanning and access alerts |
| CI/CD | Protected branches, reviewed changes, pinned actions | Build logs, dependency and secret scanning |
| Recovery | Offline/immutable backups and restore tests | Backup failure and restore-test alerts |

## 8. Communications and closure

- Provide verified, impact-focused updates to stakeholders.
- Notify affected parties and regulators when required by applicable law and policy.
- Do not disclose unverified technical claims or sensitive IOCs publicly.
- Complete a blameless lessons-learned review.
- Assign each corrective action an owner, due date, priority, and verification evidence.
- Close only when containment, eradication, recovery, and monitoring criteria are met.

## 9. Post-incident report outline

1. Executive summary
2. Scope and affected assets
3. Detection and response timeline
4. Root cause and attack path (evidence-backed)
5. Data and service impact
6. Evidence collected and chain of custody
7. Containment, eradication, and recovery
8. Control gaps and lessons learned
9. Corrective action register
10. Appendices: logs, hashes, diagrams, approvals

## 10. Analyst sign-off

- Lead analyst:
- Incident commander:
- Evidence custodian:
- Review date:
- Outstanding risks:
- Management approval:

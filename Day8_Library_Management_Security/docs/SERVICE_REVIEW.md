# Unrequested Service Review

## Goal
Identify and reduce unnecessary listening services on the Library Management System host. The included audit script is read-only and makes no system changes.

## Inventory

Linux commands:

```bash
sudo ss -tulpn
sudo systemctl --type=service --state=running
sudo systemctl list-unit-files --type=service --state=enabled
```

Run the report helper:

```bash
bash scripts/service_audit.sh
```

For each listening port, record: process, port/protocol, owner, business purpose, exposure (localhost/LAN/public), dependency, and decision.

## Decision rules

- Keep only services required for the documented application and administration.
- Bind development databases and internal dashboards to loopback or a private interface where possible.
- Restrict database ports using host/network firewalls; do not expose them to the public internet.
- Remove or disable obsolete demo servers, unused file-sharing daemons, and abandoned test services only after owner approval and dependency checks.
- Do not disable SSH, firewall, monitoring, backup, or other critical services without an approved change and recovery plan.

## Controlled closure procedure

For an approved unused systemd service:

```bash
sudo systemctl status SERVICE_NAME
sudo systemctl disable --now SERVICE_NAME
sudo systemctl status SERVICE_NAME
```

Replace `SERVICE_NAME` only after confirming the exact unit and impact. Capture before/after output, change ticket, approver, timestamp, and rollback command. If the service is package-managed, assess whether uninstalling it is appropriate; disabling and uninstalling are different actions.

## Verification and evidence

- Repeat listening-port and running-service inventory.
- Confirm required application health checks still pass.
- Confirm firewall rules expose only required ports.
- Review logs for unexpected restart attempts or dependent-service failures.
- Document exceptions with owner, reason, and review date.

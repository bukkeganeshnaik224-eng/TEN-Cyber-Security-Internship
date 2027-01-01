#!/usr/bin/env bash
# Read-only service and listening-port inventory. Does not stop services.
set -u
echo "=== Host ==="
hostname
date -Is 2>/dev/null || date
echo
echo "=== Listening TCP/UDP sockets ==="
if command -v ss >/dev/null 2>&1; then
  ss -tulpn
else
  echo "ss command not found; install iproute2 or run an equivalent platform tool."
fi
echo
echo "=== Running systemd services ==="
if command -v systemctl >/dev/null 2>&1; then
  systemctl --type=service --state=running --no-pager
else
  echo "systemctl unavailable on this platform."
fi
echo
echo "Audit is read-only. Review each service before taking action."

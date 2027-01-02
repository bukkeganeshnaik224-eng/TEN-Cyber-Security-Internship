#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: ./port_scan.sh <target-ip>"
    exit 1
fi

echo "Starting TCP port scan for $TARGET"

START=$(date +%s)

sudo nmap -sS -Pn --top-ports 100 "$TARGET" -oN results/ports.txt

END=$(date +%s)

echo "Port scan completed in $((END-START)) seconds."
echo "Results saved to results/ports.txt"
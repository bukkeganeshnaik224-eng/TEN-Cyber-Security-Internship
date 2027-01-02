#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: ./run_all_scans.sh <target-ip>"
    exit 1
fi

echo "=================================="
echo " HOSPITAL LAB - NMAP SCAN SUITE"
echo " Target: $TARGET"
echo "=================================="

mkdir -p results

bash scripts/host_discovery.sh "$TARGET"
bash scripts/port_scan.sh "$TARGET"
bash scripts/service_detection.sh "$TARGET"
bash scripts/os_detection.sh "$TARGET"

echo "=================================="
echo "All scans completed successfully."
echo "Check the results folder."
echo "=================================="
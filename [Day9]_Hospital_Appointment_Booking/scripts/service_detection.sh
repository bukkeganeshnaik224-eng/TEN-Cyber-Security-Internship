#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: ./service_detection.sh <target-ip>"
    exit 1
fi

echo "Starting service detection for $TARGET"

START=$(date +%s)

nmap -sV -Pn "$TARGET" -oN results/services.txt

END=$(date +%s)

echo "Service detection completed in $((END-START)) seconds."
echo "Results saved to results/services.txt"
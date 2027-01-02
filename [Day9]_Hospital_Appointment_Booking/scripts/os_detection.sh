#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: ./os_detection.sh <target-ip>"
    exit 1
fi

echo "Starting OS detection for $TARGET"

START=$(date +%s)

sudo nmap -O -Pn "$TARGET" -oN results/os-detection.txt

END=$(date +%s)

echo "OS detection completed in $((END-START)) seconds."
echo "Results saved to results/os-detection.txt"
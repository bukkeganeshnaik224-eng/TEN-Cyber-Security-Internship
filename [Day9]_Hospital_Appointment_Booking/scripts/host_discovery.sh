#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: ./host_discovery.sh <target-ip>"
    exit 1
fi

if ! [[ "$TARGET" =~ ^([0-9]{1,3}\.){3}[0-9]{1,3}$ ]]; then
    echo "Error: Provide a valid IPv4 address."
    exit 1
fi

mkdir -p results

echo "Starting host discovery for $TARGET"
START=$(date +%s)

sudo nmap -sn "$TARGET" -oN results/host-discovery.txt

END=$(date +%s)
echo "Host discovery completed in $((END-START)) seconds."
echo "Results saved to results/host-discovery.txt"
#!/usr/bin/env python3
"""Measure wall-clock duration of a command."""
import argparse
import subprocess
import time
from datetime import datetime

parser = argparse.ArgumentParser()
parser.add_argument("--label", required=True)
parser.add_argument("command", nargs=argparse.REMAINDER)
args = parser.parse_args()
cmd = args.command[1:] if args.command[:1] == ["--"] else args.command
if not cmd:
    parser.error("Provide a command after --")
started = datetime.now().astimezone().isoformat(timespec="seconds")
begin = time.perf_counter()
result = subprocess.run(cmd, check=False)
elapsed = time.perf_counter() - begin
print(f"Activity: {args.label}")
print(f"Started: {started}")
print(f"Duration: {elapsed:.2f} seconds")
print(f"Exit code: {result.returncode}")
raise SystemExit(result.returncode)

import hashlib
import json
import re
import sys
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parents[1] / "config.json"

def main():
    try:
        config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        filename = config.get("file_to_verify")
        expected = config.get("expected_sha256", "")
        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("'file_to_verify' must be a non-empty string")
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
            raise ValueError("'expected_sha256' must contain exactly 64 hexadecimal characters")

        target = Path(filename)
        if not target.is_absolute():
            target = Path.cwd() / target
        if not target.is_file():
            raise FileNotFoundError(f"File not found: {target}")

        digest = hashlib.sha256()
        with target.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
        actual = digest.hexdigest()
        print(f"File: {target.name}")
        print(f"SHA256: {actual}")
        print("Integrity: MATCH" if actual.lower() == expected.lower() else "Integrity: MISMATCH")
        return 0 if actual.lower() == expected.lower() else 1
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())

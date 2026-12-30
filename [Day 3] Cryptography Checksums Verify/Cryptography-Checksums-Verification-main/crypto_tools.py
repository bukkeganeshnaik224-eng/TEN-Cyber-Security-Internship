"""Utilities for SHA256 checksums and safe MD5 dictionary demonstrations."""
from __future__ import annotations

import hashlib
import hmac
from pathlib import Path
from typing import Iterable


def sha256_file(file_path: str | Path) -> str:
    """Return the SHA256 hex digest for an existing file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_sha256(file_path: str | Path, expected_hash: str) -> bool:
    """Compare a file's SHA256 digest with an expected 64-character hex digest."""
    if not isinstance(expected_hash, str):
        raise TypeError("Expected checksum must be a string.")
    expected_hash = expected_hash.strip().lower()
    if len(expected_hash) != 64 or any(c not in "0123456789abcdef" for c in expected_hash):
        raise ValueError("A SHA256 checksum must contain exactly 64 hexadecimal characters.")
    actual_hash = sha256_file(file_path)
    return hmac.compare_digest(actual_hash, expected_hash)


def md5_hash_text(text: str) -> str:
    """Return an MD5 digest for a lab demonstration (MD5 is not secure for passwords)."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def recover_md5_from_dictionary(target_hash: str, candidates: Iterable[str]) -> str | None:
    """Find a matching value in a small, user-provided educational word list."""
    target_hash = target_hash.strip().lower()
    if len(target_hash) != 32 or any(c not in "0123456789abcdef" for c in target_hash):
        raise ValueError("An MD5 hash must contain exactly 32 hexadecimal characters.")
    for candidate in candidates:
        if md5_hash_text(candidate) == target_hash:
            return candidate
    return None

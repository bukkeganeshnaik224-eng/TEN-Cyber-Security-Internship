"""Command-line interface for the cryptography checksum lab."""
import argparse
from pathlib import Path
from crypto_tools import sha256_file, verify_sha256, md5_hash_text, recover_md5_from_dictionary


def main():
    parser = argparse.ArgumentParser(description="SHA256 checksum and MD5 learning lab")
    sub = parser.add_subparsers(dest="command", required=True)

    sha = sub.add_parser("sha256", help="Generate a file SHA256 checksum")
    sha.add_argument("file")

    verify = sub.add_parser("verify", help="Verify a file against a SHA256 checksum")
    verify.add_argument("file")
    verify.add_argument("checksum")

    md5 = sub.add_parser("md5", help="Generate an MD5 hash for a text value")
    md5.add_argument("text")

    crack = sub.add_parser("md5-dictionary", help="Check an MD5 hash against a local wordlist")
    crack.add_argument("hash")
    crack.add_argument("wordlist")

    args = parser.parse_args()
    try:
        if args.command == "sha256":
            print(f"SHA256: {sha256_file(args.file)}")
        elif args.command == "verify":
            valid = verify_sha256(args.file, args.checksum)
            print("CHECKSUM MATCH: file is unchanged." if valid else "CHECKSUM MISMATCH: file may have changed.")
            raise SystemExit(0 if valid else 1)
        elif args.command == "md5":
            print(f"MD5: {md5_hash_text(args.text)}")
        elif args.command == "md5-dictionary":
            candidates = Path(args.wordlist).read_text(encoding="utf-8").splitlines()
            result = recover_md5_from_dictionary(args.hash, candidates)
            print(f"Match found: {result}" if result is not None else "No match in supplied wordlist.")
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()

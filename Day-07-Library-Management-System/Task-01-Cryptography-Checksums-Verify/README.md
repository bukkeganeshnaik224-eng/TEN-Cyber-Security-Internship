# Day 7 – Task 1: Cryptography Checksums Verify
**Project:** Library Management System

## Objective
Practice SHA-256 integrity verification, GPG file signing, and a controlled MD5 hash demonstration using only authorised sample data.

## Setup
1. Copy `config.example.json` to `config.json`.
2. Update the paths and expected SHA-256 value for your own test file.
3. Run `python src/verify_sha256.py`.
4. Follow `notes/gpg-signing.md` to create a local GPG key and sign a test file.
5. For the MD5 exercise, use only hashes you created yourself or hashes explicitly supplied for this lab. See `src/md5_demo.py`.

## Configuration
Settings are stored in `config.json`, not hard-coded in the scripts. Do not commit private keys, passwords, or real user data.

## Validation and error handling
The checksum script checks required config fields, missing files, and malformed SHA-256 values. It reports errors without exposing secrets.

## Testing
Run:
```bash
python -m unittest discover -s tests -v
```

## Evidence to add before submission
- Screenshot of successful SHA-256 verification in your own lab.
- Screenshot showing GPG signing and signature verification.
- Screenshot/output of your controlled MD5 demonstration.
- Record the actual filename, command, result, and date in `notes/lab-results.md`.

**Important:** This is a starter lab pack. No real PCAPs, project data, screenshots, GPG keys, or completed lab results are included. Add evidence from your own authorised practical work.

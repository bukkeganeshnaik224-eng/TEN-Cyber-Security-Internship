# Cryptography Checksums Verification

**TEN Internship – Day 3 | Level 3**

A beginner-friendly Python lab demonstrating SHA256 checksum generation and verification, GPG digital signatures, an MD5 dictionary exercise, input validation, and automated tests.

## Requirements

- Python 3.10 or newer
- GPG / GnuPG for the signing section (optional for the Python tests)

## 1. Run the Python checksum tools

Open PowerShell in this project folder.

Generate a SHA256 checksum:

```powershell
python main.py sha256 sample.txt
```

Verify it (replace the example with the actual 64-character hash printed above):

```powershell
python main.py verify sample.txt YOUR_SHA256_HASH
```

To demonstrate a mismatch, change the file and run the verification again using the old checksum.

## 2. MD5 learning exercise

Generate an MD5 digest for a sample phrase:

```powershell
python main.py md5 hello123
```

Check a hash against the small local demonstration wordlist:

```powershell
python main.py md5-dictionary YOUR_32_CHARACTER_MD5_HASH wordlist.txt
```

This is a limited educational dictionary demonstration, not a general-purpose password-cracking tool. MD5 is cryptographically broken and must not be used to store passwords or protect new systems.

## 3. GPG key generation and digital signing

Install GnuPG from the official GnuPG website if it is not already installed. Open a new PowerShell window after installation, then check:

```powershell
gpg --version
```

Create a personal test key:

```powershell
gpg --full-generate-key
```

Choose the suggested RSA and RSA option, use an appropriate key size, set an expiry if desired, and enter a name/email for this lab. Protect the private key with a strong passphrase. Do not share or upload your private key or passphrase.

List public keys:

```powershell
gpg --list-keys
```

List secret keys:

```powershell
gpg --list-secret-keys
```

Create an armored detached signature for the sample file:

```powershell
gpg --armor --detach-sign sample.txt
```

This creates `sample.txt.asc`. Verify it:

```powershell
gpg --verify sample.txt.asc sample.txt
```

A successful verification confirms the signature matches the file and the corresponding public key. For identity trust, independently verify the key fingerprint with its owner.

## 4. Automated tests

Run all unit tests:

```powershell
python -m unittest discover -s tests -v
```

The tests cover SHA256 generation, valid and invalid checksum verification, missing-file handling, MD5 generation, dictionary match/no-match, and invalid MD5 input.

## Project files

- `crypto_tools.py` – reusable checksum and MD5 functions
- `main.py` – command-line interface
- `tests/test_crypto_tools.py` – automated unit tests
- `sample.txt` – sample input file
- `wordlist.txt` – tiny local dictionary for the demonstration

## Input validation and safety

- Missing files are reported clearly.
- SHA256 and MD5 input formats are validated.
- MD5 is included only to explain legacy hashes and dictionary matching. Never use MD5 for password storage or security-sensitive integrity checks.
- Keep your GPG private key and passphrase private.

## Submission evidence

Run the commands on your own computer and capture genuine screenshots of:
1. SHA256 generation and successful verification.
2. GPG key listing and signature verification.
3. MD5 dictionary demonstration.
4. Automated unit tests passing.

Do not use fabricated screenshots. Add your own screenshots to this repository if desired.

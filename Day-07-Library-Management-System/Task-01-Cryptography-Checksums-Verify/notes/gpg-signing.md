# GPG signing and verification (local lab)

Use a disposable test file and a key created for this exercise. Keep your private key private.

1. Check GPG is installed: `gpg --version`
2. Create a key interactively: `gpg --full-generate-key`
3. List public keys: `gpg --list-keys`
4. Sign a test file: `gpg --armor --detach-sign sample-library-record.txt`
5. Verify the signature: `gpg --verify sample-library-record.txt.asc sample-library-record.txt`

Record the key type, date, commands, and verification result in `lab-results.md`. Do not upload private key material.

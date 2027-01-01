# Task 1 — Hardening System SSH Access

## Objective
Reduce the remote-administration attack surface for the Library Management System host by using key-based SSH authentication, limiting privileges, and auditing exposed services.

## A. Create and authorise an SSH key

On the administrator's trusted workstation:

```bash
ssh-keygen -t ed25519 -a 64 -f ~/.ssh/id_ed25519_library_admin
```

Use a strong passphrase. Keep `id_ed25519_library_admin` private. Transfer only the `.pub` public key to the server using a trusted channel.

On the server, as the intended account:

```bash
mkdir -p ~/.ssh
chmod 700 ~/.ssh
touch ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
# Append the single-line public key to ~/.ssh/authorized_keys using a secure editor.
```

Confirm ownership and permissions:

```bash
chown -R "$USER":"$(id -gn)" ~/.ssh
```

Test from a second terminal:

```bash
ssh -i ~/.ssh/id_ed25519_library_admin adminuser@library-server.example.net
```

Do not remove the old access method until key login has been verified and recovery access is available.

## B. Apply server hardening safely

1. Back up the current configuration: `sudo cp /etc/ssh/sshd_config /etc/ssh/sshd_config.bak`
2. Review `config/sshd_config.hardening.example`; merge appropriate settings into the real config.
3. Set `AllowUsers` to actual approved administrators if appropriate.
4. Validate syntax: `sudo sshd -t`.
5. Reload (not blindly restart): `sudo systemctl reload ssh`.
6. From a second terminal, verify a new key-based login.
7. Check authentication logs and confirm no legitimate administrator is locked out.

Service name may be `sshd` rather than `ssh` on some distributions. Confirm your platform.

## C. SSH security verification

- Root login denied.
- Public-key authentication enabled.
- Password and keyboard-interactive authentication disabled only after key access is confirmed.
- Empty passwords denied.
- Authentication attempts and login grace period limited.
- Forwarding features disabled unless a documented use case requires them.
- SSH logs retained and monitored.
- Firewall permits SSH only from approved management networks where feasible.
- Keys are unique per administrator/device and are rotated/revoked when access ends.

## D. Rollback

If validation or access tests fail, use the still-open administrative session or console access to restore the backup, run `sshd -t`, and reload the service. Never make remote SSH changes without a recovery path.

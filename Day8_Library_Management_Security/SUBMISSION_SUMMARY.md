# Day 8 Submission Summary

## Task 1 — Hardening System SSH Access
Delivered SSH server/client configuration examples, a public-key authorisation procedure, verification and rollback guidance, plus a read-only service inventory script and controlled service-disable workflow.

## Task 2 — Post-Incident Forensic Briefing
Delivered an incident briefing covering SSH/host/application/database/network IOCs, immediate response, containment, evidence preservation and chain of custody, timeline analysis, eradication, recovery, defensive controls, communications, and closure.

## New requirement — Automated tests
Added `.github/workflows/tests.yml`. GitHub Actions runs the Python unit test suite on every push and pull request.

## Validation
Run:
```bash
python -m unittest discover -s tests -v
```

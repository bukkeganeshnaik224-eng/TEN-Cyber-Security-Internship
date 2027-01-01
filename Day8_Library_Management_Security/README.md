# Library Management System — Day 8 Security Tasks

**Day 8 · Task 1:** Hardening System SSH Access  
**Day 8 · Task 2:** Post-Incident Forensic Briefing  
**Level:** 8 (Intermediate)

This submission is a security-focused starter project for a small Python Library Management System. It includes safe SSH hardening templates, key-authorisation guidance, a service-exposure review, an incident-response/forensics briefing, input validation, tests, and GitHub Actions CI.

## Project structure

```text
.
├── app/
│   ├── __init__.py
│   └── library.py
├── config/
│   ├── sshd_config.hardening.example
│   └── ssh_client_config.example
├── docs/
│   ├── SSH_HARDENING.md
│   ├── SERVICE_REVIEW.md
│   ├── POST_INCIDENT_FORENSIC_BRIEFING.md
│   └── DESIGN_NOTES.md
├── scripts/
│   └── service_audit.sh
├── tests/
│   └── test_library.py
├── .github/workflows/tests.yml
├── .gitignore
└── requirements-dev.txt
```

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

The sample app is intentionally a small in-memory domain module, not a production web server. It demonstrates validation and testable business logic without exposing a network service.

## Security notes

- SSH configuration files are **examples**. Review and adapt them before use.
- Keep an existing administrative session open while testing SSH changes. Validate with `sshd -t` and confirm a second session works before closing the first.
- Do not disable password authentication until key-based login has been tested for the correct account.
- Never paste private keys into source control, chat, tickets, or this repository.
- The service audit script is read-only. It reports listening ports and enabled services; it does not stop or disable anything.
- Only close services you own or are authorised to administer. Confirm dependencies and recovery access first.

## Day 8 completion checklist

- [x] SSH server and client configuration examples
- [x] SSH public-key authorisation instructions
- [x] Unrequested-service audit and closure procedure
- [x] Library system input validation and unit tests
- [x] Post-incident forensic checklist and evidence-handling notes
- [x] GitHub Actions workflow runs tests on every push and pull request
- [x] Design notes, error handling, and edge-case coverage

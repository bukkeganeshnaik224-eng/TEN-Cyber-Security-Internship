# Design Notes

- Kali Linux is the tester VM; Ubuntu LTS is the target VM.
- Both VMs use an isolated Host-only/Internal network.
- Flask exposes `/health` and `/appointments` on port 5000.
- Allow-list validation is used for department; name, email, and date are validated.
- Malformed/non-JSON bodies are rejected; debug mode is disabled.
- The demo stores no patient data.
- Limitations: no authentication, authorization, TLS, database, rate limiting, CSRF controls, or audit logging. Not production-ready.

# Day 7 – Task 2: Burp Intercepting Proxy Labs
**Project:** Library Management System

## Objective
Use Burp Suite Community Edition (or an equivalent intercepting proxy) to inspect and test requests to a local Library Management System instance that you own or are authorised to assess.

## Scope and safety
- Target only your local lab, such as `http://127.0.0.1:<your-port>`.
- Do not intercept other people's traffic or test public systems without written permission.
- Use dummy accounts and sample library records.
- Do not include real passwords, session tokens, or personal data in screenshots or notes.

## Configuration
Copy `config.example.json` to `config.json` and set your local base URL and proxy listener details. Keep settings outside source code. Do not commit secrets.

## Lab workflow
1. Start your local Library Management System.
2. Configure your browser to use the local Burp proxy listener.
3. Confirm that a request to your local app appears in Burp Proxy.
4. Inspect a normal request and response; note method, path, status, and relevant parameters.
5. In Repeater, change one harmless test parameter at a time using dummy data.
6. Check server-side validation, authorisation, and error handling.
7. Restore the original request and document the observed result.

## Test cases
See `tests/test-cases.md`. Record actual outcomes; do not mark tests passed without running them.

## Evidence to add before submission
Add genuine screenshots of the proxy setup, an intercepted local request, a Repeater test, and the application's response. Complete `notes/lab-notes.md` and `findings/security-findings.md`.

**Important:** This is a starter pack. It does not contain a running Library Management System, Burp capture, or completed findings. Add evidence from your own authorised practical work.

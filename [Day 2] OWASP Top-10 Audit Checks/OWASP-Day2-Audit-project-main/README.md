# TEN Day 2 – OWASP Top-10 Audit Checks

## Objective

Inspect sample insecure templates for common web security weaknesses, including SQL Injection, Cross-Site Scripting (XSS), and Insecure Direct Object References (IDOR).

This project demonstrates safer coding practices, input validation, and access-control checks using Python and Flask.

> **Important:** This is a learning/demo implementation. It does not claim that TEN's supplied sample templates have been audited. Actual findings must be recorded after inspecting the supplied templates.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Git and GitHub

## Requirements

- Python 3.10 or newer
- pip
- VS Code or another code editor

## Installation and Setup

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py init_db.py
py app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## Security Checks

### 1. SQL Injection

**Risk:** Attackers may manipulate database queries when applications directly combine user input with SQL statements.

**Prevention:** This project uses parameterized SQL queries instead of directly inserting user input into SQL statements.

**Result:** Helps prevent SQL injection through the username input.

### 2. Cross-Site Scripting (XSS)

**Risk:** Attackers may inject malicious JavaScript into web pages through untrusted user input.

**Prevention:** The frontend uses JavaScript `textContent` instead of `innerHTML` to display returned text.

**Result:** Prevents the displayed text from being interpreted as HTML.

### 3. Insecure Direct Object Reference (IDOR)

**Risk:** A user may change an object ID in a URL and access another user's information without authorization.

**Prevention:** The demo checks whether the requested profile ID matches the demo user ID.

**Test Results:**

- User 1 accessing profile 1: Authorized.
- User 1 accessing profile 2: Unauthorized (403 Forbidden).

**Important:** The `X-Demo-User-ID` header is only a teaching demonstration. It is not real authentication and must not be used in production.

## Input Validation

The application checks:

| Test Case | Expected Result |
|---|---|
| Empty username | 400 Bad Request |
| Username longer than 50 characters | 400 Bad Request |
| Existing username | 200 OK |
| Unknown username | 404 Not Found |
| Missing demo identity | 401 Unauthorized |
| Accessing another user's profile | 403 Forbidden |

## IDOR Testing

Authorized request:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/profile/1" -Headers @{"X-Demo-User-ID"="1"}
```

Expected result: User 1's profile is displayed.

Unauthorized request:

```powershell
Invoke-RestMethod -Uri "http://127
# Day 9 – Hospital Appointment Booking Security Lab
**Tasks:** Offensive Virtual Lab Environment + Nmap Host Reconnaissance | **Level:** 9 (Intermediate)

## Overview
A local-only training package with a small hospital appointment booking demo, an isolated Kali tester VM + Ubuntu target VM lab plan, input validation, tests, Nmap commands, and timing-record templates. This is not a real hospital system.

## 1. Safe virtual lab setup
Create two VMs in VirtualBox or VMware:
- **Tester:** Kali Linux with Nmap.
- **Target:** Ubuntu LTS with Python 3.
- Network: **Host-only** or **Internal Network** only. Do not use Bridged networking.
- Use fictional data only. Never scan public or third-party systems.

Example lab IPs (adjust to your host-only subnet):
- Kali: `192.168.56.10`
- Ubuntu target: `TARGET_IP`

From Kali, verify the target:
```bash
ping -c 2 TARGET_IP
```

## 2. Start the target application
On Ubuntu, copy this project and run:
```bash
cd app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
The app listens on port 5000. Confirm on the target:
```bash
curl -i http://127.0.0.1:5000/health
```
Confirm from Kali, replacing the sample IP if needed:
```bash
curl -i http://TARGET_IP:5000/health
```

## 3. Task 1 – Offensive Virtual Lab Environment
1. Create Kali and Ubuntu VMs.
2. Attach both to the same isolated Host-only/Internal network.
3. Start the demo application on Ubuntu.
4. Capture screenshots of VM network settings and the `/health` response.
5. Record actual setup and test durations in the timing table.
6. Take a clean VM snapshot before testing.

## 4. Task 2 – Nmap Host Reconnaissance
Run only against your isolated target VM IP. Replace `TARGET_IP` if necessary.

### Host discovery
```bash
nmap -sn TARGET_IP -oN results/host-discovery.txt
```
### Port-state mapping
```bash
sudo nmap -sS -Pn --top-ports 100 TARGET_IP -oN results/ports.txt
```
### Service/version detection
```bash
nmap -sV -Pn -p 5000 TARGET_IP -oN results/services.txt
```
### OS fingerprinting
```bash
sudo nmap -O -Pn TARGET_IP -oN results/os-detection.txt
```
### Optional combined scan
```bash
sudo nmap -sS -sV -O -Pn --top-ports 100 TARGET_IP -oN results/combined.txt
```
OS detection may be inconclusive in virtualized environments. Record the real output; do not invent a result.

## 5. Input checks and tests
The demo validates name, email, date, and department. Invalid requests return HTTP 400. The app does not save patient data.

Run:
```bash
cd app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

## 6. Timing measurements – enter your actual results
Do not submit guessed timings. Use the helper:
```bash
python3 scripts/measure.py --label "pytest" -- python -m pytest -q
```

| Activity | Actual duration | Date/time | Evidence |
|---|---:|---|---|
| VM creation + isolated network | ____ min ____ sec | __________ | screenshot |
| Target app install + startup | ____ min ____ sec | __________ | screenshot |
| Automated tests | ____ sec | __________ | pytest output |
| Nmap host discovery | ____ sec | __________ | host-discovery.txt |
| Nmap port scan | ____ sec | __________ | ports.txt |
| Nmap service detection | ____ sec | __________ | services.txt |
| Nmap OS detection | ____ sec | __________ | os-detection.txt |
| Optional combined scan | ____ sec | __________ | combined.txt |

## 7. Design notes and limitations
- Training demo only; not suitable for production or real patient information.
- No database or patient-data persistence.
- No authentication, authorization, TLS, rate limiting, CSRF protection, or audit logging.
- Nmap results depend on firewall rules, privileges, and VM network configuration.
- Keep configuration outside source code where practical; use the VM IP as a command-line value.

## 8. Edge cases to test
- Missing name; one-character name; invalid email; malformed JSON.
- Date in the past; invalid date format; unsupported department.
- Valid fictional appointment request; unknown route; wrong HTTP method.

## 9. Evidence checklist
- [ ] VM network settings screenshots.
- [ ] Target `/health` screenshot.
- [ ] Passing `pytest -q` output.
- [ ] Nmap host discovery, port, service, and OS output files.
- [ ] Actual timing values filled in above.
- [ ] No real patient data and no scans outside the isolated lab.

## Submission
Add your own screenshots and actual Nmap output under `evidence/`, then update the timing table before uploading. This package does not claim that scans or VM setup have already been performed.

## Performance Measurement – Day 9

The execution time of the automated test suite was measured using
`scripts/measure.py` and Python's high-resolution performance timer.

| Metric | Result |
|---|---:|
| Activity | Day 9 Pytest Test Suite |
| Date | 2027-01-02 |
| Total command execution time | 2.34 seconds |
| Pytest execution time | 0.54 seconds |
| Tests collected | 11 |
| Tests passed | 11 |
| Tests failed | 0 |
| Exit code | 0 |

**Result:** All 11 automated tests passed successfully.

### Flask Health API Performance

Measured using the local Flask health endpoint.

| Metric | Result |
|---|---:|
| Endpoint | GET /health |
| HTTP Status | 200 OK |
| Response | Healthy |
| Total command execution time | 0.98 seconds |
| Exit code | 0 |

**Result:** The Flask health endpoint responded successfully.

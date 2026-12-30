# TEN Day 2 – Task 2: Wireshark Packet Analysis

## Objective
Analyze the PCAP/PCAPNG capture supplied for the TEN training task and investigate:
1. Plaintext authentication or other sensitive data sent without encryption.
2. Suspicious ARP activity that may indicate ARP spoofing.
3. Unusual DNS queries or responses.

> Important: This is a report template and analysis workspace. No PCAP file was supplied when this starter project was created, so no actual packet findings are claimed. Complete the analysis using the capture provided by TEN.

## Requirements
- Wireshark
- The authorized PCAP or PCAPNG file supplied for the task

Download Wireshark from: https://www.wireshark.org/download.html

## How to analyze

1. Open Wireshark.
2. Select **File → Open** and choose the TEN-provided `.pcap` or `.pcapng` file.
3. Apply the display filters below one at a time.
4. Inspect packet details and relevant conversations.
5. Record evidence in `findings.md`.
6. Save screenshots in the `screenshots/` folder.
7. Do not conclude that an attack occurred based on a filter match alone; verify packet details and context.

## Useful display filters

### HTTP traffic
```text
http
```

### HTTP POST requests
```text
http.request.method == "POST"
```

### ARP packets
```text
arp
```

### DNS packets
```text
dns
```

### DNS queries only
```text
dns.flags.response == 0
```

### DNS responses only
```text
dns.flags.response == 1
```

### TCP traffic
```text
tcp
```

## What to inspect

### 1. Plaintext authentication
- Look for protocols that may transmit credentials without encryption, such as HTTP or Telnet.
- Inspect packet details and follow a stream only when appropriate.
- Do not publish real passwords, tokens, cookies, or personal data in screenshots or reports. Redact sensitive values.
- HTTPS traffic is encrypted in transit; do not claim credentials are visible merely because a login request exists.

### 2. ARP activity
- Review ARP requests and replies.
- Check whether an IP address appears to be associated with unexpected or changing MAC addresses.
- Consider whether duplicate or unsolicited ARP replies have a legitimate explanation.
- A packet capture alone may not prove ARP spoofing; describe evidence and uncertainty carefully.

### 3. Unusual DNS traffic
- Review queried domain names, response codes, record types, and query frequency.
- Look for unexpected domains, unusually long or random-looking names, high query volume, or unusual record types.
- Consider normal software, browser, and operating-system background traffic before calling a query suspicious.

## Evidence and screenshots
Save screenshots in `screenshots/`. Suggested names:
- `01-http-review.png`
- `02-arp-review.png`
- `03-dns-review.png`

Ensure screenshots show the applied display filter and relevant packet details. Redact sensitive information.

## Final checklist
- [ ] Opened the actual TEN-provided capture.
- [ ] Reviewed HTTP/authentication-related traffic.
- [ ] Reviewed ARP traffic.
- [ ] Reviewed DNS traffic.
- [ ] Recorded packet numbers, timestamps, observations, and limitations in `findings.md`.
- [ ] Added redacted screenshots.
- [ ] Avoided claiming findings that are not supported by the capture.

## Scope and safety
Analyze only the capture supplied for this training task or traffic you are authorized to inspect. This project is an educational analysis template, not a claim that suspicious activity was found.

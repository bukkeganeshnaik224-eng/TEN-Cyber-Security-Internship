# Wireshark Packet Analysis – Findings

**Analyst:**  
**Capture filename:**  
**Analysis date:**  
**Wireshark version:**  

> Complete this report from the actual TEN-provided PCAP/PCAPNG. Do not invent packet numbers, IP addresses, domains, credentials, or findings.

## 1. Plaintext authentication review

- **Filter used:** `http` / `http.request.method == "POST"` (as applicable)
- **Relevant packet number(s):**
- **Protocol / service:**
- **Observation:**
- **Is sensitive data visibly unencrypted?** Yes / No / Inconclusive
- **Evidence screenshot:**
- **Assessment and limitations:**

Do not include actual passwords, session cookies, tokens, or personal information. Redact them.

## 2. ARP review

- **Filter used:** `arp`
- **Relevant packet number(s):**
- **Observed IP/MAC relationship(s):**
- **Observation:**
- **Evidence suggesting suspicious behavior:**
- **Benign explanations considered:**
- **Assessment:** Suspicious / No clear indication / Inconclusive
- **Evidence screenshot:**

A duplicate or unsolicited ARP packet alone does not prove spoofing.

## 3. DNS review

- **Filter used:** `dns` and/or `dns.flags.response == 0`
- **Relevant packet number(s):**
- **Queried domain(s):** (redact if needed)
- **Query frequency / record types / response codes:**
- **Observation:**
- **Why it may be unusual:**
- **Benign explanations considered:**
- **Assessment:** Suspicious / No clear indication / Inconclusive
- **Evidence screenshot:**

## 4. Summary

Summarize only what the packet capture supports. Clearly distinguish confirmed observations from suspicions and unknowns.

## 5. Recommendations

List practical recommendations based on the evidence, such as using encrypted protocols, monitoring unexpected ARP changes, or reviewing unusual DNS activity. Do not recommend remediation for an attack that was not established by the capture.

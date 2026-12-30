# Library Management System – PCAP Analysis Notes

**Day:** 6  
**Task:** Wireshark Packet Analysis  
**Domain:** Cyber Security

## 1. Objective

To analyse network traffic associated with a Library Management System using Wireshark and identify potential security issues in an authorised lab environment.

## 2. Tools Used

- Wireshark
- PCAP Network Capture File
- Library Management System Lab
- Windows/Linux Environment

## 3. Analysis Scope

The analysis focuses on:

1. HTTP traffic inspection.
2. Authentication information exposure.
3. ARP packet analysis.
4. DNS request and response analysis.
5. Suspicious network communication.

## 4. HTTP Traffic Analysis

HTTP packets were reviewed to understand communication between the browser and the Library Management System server.

Things examined:
- HTTP request methods.
- Request and response headers.
- URLs and parameters.
- Potential plaintext information exposure.

**Observation:** [Record actual findings from the PCAP.]

## 5. Authentication Security Analysis

Reviewed captured authentication traffic to understand whether sensitive information could be exposed through unencrypted communication.

Security recommendation:
Use HTTPS and secure authentication mechanisms.

**Observation:** [Record verified findings.]

## 6. ARP Analysis

Reviewed ARP packets to understand IP-to-MAC address resolution.

Potential warning indicators:
- Unexpected IP-to-MAC address changes.
- Duplicate IP address announcements.
- Unusual ARP reply patterns.

**Observation:** [Record actual findings.]

## 7. DNS Traffic Analysis

Reviewed DNS requests and responses to understand domain resolution activity.

Things examined:
- Requested domain names.
- DNS response information.
- Repeated requests.
- Unusual domain patterns.

**Observation:** [Record actual findings.]

## 8. Security Recommendations

- Use HTTPS for application communication.
- Protect authentication information.
- Monitor unusual ARP activity.
- Review suspicious DNS requests.
- Maintain network traffic monitoring.
- Apply appropriate firewall rules.

## 9. Conclusion

This exercise improved my understanding of PCAP analysis, HTTP inspection, ARP behaviour, and DNS traffic monitoring using Wireshark.

The analysis helped me understand how network packet inspection supports the identification of potential security risks in a Library Management System.

**Note:** Only verified observations from the authorised lab capture should be reported.
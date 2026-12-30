# Day 3 – Burp Intercepting Proxy Labs

**Domain:** Cyber Security  
**Topic:** Burp Suite Intercepting Proxy  
**Date:** 30 December 2026

## 1. Introduction

Burp Suite is a web application security testing tool used to inspect and analyse HTTP and HTTPS traffic between a browser and a web server.

An intercepting proxy allows security testers to capture requests, inspect their contents, and understand how web applications communicate with servers.

## 2. Objectives

The main objectives of this practical exercise are:

- Understand Burp Suite Proxy.
- Configure a local browser proxy.
- Capture HTTP requests and responses.
- Analyse HTTP headers and parameters.
- Understand parameter tampering.
- Test input validation.
- Perform basic web application security testing.

## 3. Tools Required

| Tool | Purpose |
|---|---|
| Burp Suite Community Edition | Web security testing |
| Mozilla Firefox | Browser testing |
| PortSwigger Academy | Authorised practice labs |
| Windows 11 | Operating environment |

## 4. Burp Suite Proxy Configuration

The following proxy settings can be used for a local Burp Suite setup.

| Setting | Value |
|---|---|
| Proxy Address | 127.0.0.1 |
| Proxy Port | 8080 |
| Protocol | HTTP |
| Tool | Burp Suite Community Edition |

**Explanation:**

The browser sends its traffic through the local Burp Suite proxy. This allows the tester to inspect HTTP requests and responses.

## 5. HTTP Request Interception

HTTP request interception is the process of capturing browser requests before they reach the destination server.

Important request components:

- Request Method
- Request URL
- HTTP Headers
- Query Parameters
- Request Body

**Observation:** Record an actual intercepted request from your authorised practice lab.

## 6. HTTP Request and Response Analysis

An HTTP request contains information sent from a browser to a server.

An HTTP response contains the server's reply.

Important response components:

- HTTP Status Code
- Response Headers
- Response Body
- Content Type

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 301 | Moved Permanently |
| 400 | Bad Request |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

## 7. Parameter Analysis

Parameters are values sent to a web application through URLs or request bodies.

Example:

`https://example.com/profile?id=101`

Here:

- Parameter name: id
- Parameter value: 101

Parameter analysis helps testers understand how applications process user-supplied data.

## 8. Parameter Tampering

Parameter tampering involves modifying request parameters to observe how an application handles different inputs.

In an authorised practice lab, testers can examine:

- Normal parameter values.
- Modified parameter values.
- Missing parameters.
- Invalid parameter values.

The application should validate inputs and enforce appropriate access controls.

## 9. Input Validation

Input validation ensures that an application accepts only appropriate input.

Important test conditions:

1. Empty input.
2. Invalid input.
3. Very large input.
4. Incorrect data type.
5. Normal input.

Expected behaviour should be recorded and compared with actual application responses.

## 10. Security Best Practices

- Validate all user inputs.
- Use server-side validation.
- Implement proper access controls.
- Avoid exposing sensitive information.
- Handle application errors safely.
- Use HTTPS for secure communication.
- Perform regular security testing.

## 11. Practical Observations

Record your actual observations below:

| Activity | Observation |
|---|---|
| Proxy Configuration | [Enter your result] |
| HTTP Interception | [Enter your result] |
| Request Analysis | [Enter your result] |
| Parameter Testing | [Enter your result] |
| Input Validation | [Enter your result] |

## 12. Learning Outcomes

After completing this practical exercise, I learned:

1. How an intercepting proxy works.
2. How to configure Burp Suite.
3. How to inspect HTTP requests and responses.
4. How to analyse request parameters.
5. How parameter tampering works.
6. Why input validation is important.
7. How Burp Suite supports web application security testing.

## 13. Conclusion

This practical exercise helped me understand the fundamentals of Burp Suite Intercepting Proxy.

I learned about HTTP traffic interception, request analysis, parameter testing, and input validation.

These concepts are useful for identifying and understanding potential web application security vulnerabilities.

**Safety:** All testing must be performed in authorised educational environments. Never test systems without permission.
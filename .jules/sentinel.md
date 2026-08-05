## 2026-08-05 - [SSO SAML Assertion XML Parser Vulnerabilities]
**Vulnerability:** Standard Python `xml.etree.ElementTree` is vulnerable to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) attacks, which can allow malicious actors to perform Server-Side Request Forgery (SSRF), access local files, or trigger Denial of Service (DoS).
**Learning:** Federated identity assertions using SAML rely heavily on XML documents. Processing untrusted SAML assertion payloads with the standard XML library risks exposing internal resources and memory exhaustion.
**Prevention:** Always use the `defusedxml` package when parsing untrusted XML payloads such as SAML assertions.

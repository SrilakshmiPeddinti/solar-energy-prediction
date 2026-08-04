# Sentinel's Journal: Critical Learnings Only

## 2026-07-23 - XML Injection in SAML SSO Assertions
**Vulnerability:** The SAML SSO Assertion validator parsed raw XML string payloads using weak custom matching patterns (`len(saml_response_xml) > 10`), exposing the system to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) vulnerabilities.
**Learning:** Standard library XML parsers or custom string-matching patterns fail to validate the physical or structural security of XML documents, which could allow malicious users to extract files or cause denial of service (DoS) via XML bomb attacks.
**Prevention:** Always use the `defusedxml` package to safely parse and validate untrusted XML payloads (like SAML responses) in the security modules.

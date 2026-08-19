## 2026-03-30 - Safe SAML Assertion Parsing with DefusedXML
**Vulnerability:** Standard XML parsers in Python (e.g. `xml.etree.ElementTree`) are vulnerable to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) attacks when handling untrusted SAML assertions.
**Learning:** Raw string length and basic regex checks on XML payloads fail to prevent parser-level entity expansion or external entity fetching vulnerabilities.
**Prevention:** Always parse untrusted SAML/XML payloads using `defusedxml.ElementTree` to automatically disable entity resolution and external DTD access before processing claims.

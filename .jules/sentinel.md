# Sentinel Security Journal - Critical Learnings Only

## 2026-08-03 - Mitigating XXE and XML Entity Expansion in SAML SSO Assertions
**Vulnerability:** SAML SSO token authentication endpoints frequently accept raw XML strings (SAML assertions) from clients. If parsed with standard, unconfigured Python XML libraries (such as `xml.etree.ElementTree` or `lxml`), they are vulnerable to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs / Denial of Service) attacks. This can leak local files or cause infinite recursion/memory exhaustion.
**Learning:** Many developers assume XML parsing is safe by default, or rely on simple string checks (like length or substring existence) to mock SAML token validation, which leaves downstream production code vulnerable when a real parser is integrated.
**Prevention:** Always use the `defusedxml` package (e.g., `defusedxml.ElementTree`) when parsing untrusted XML inputs in Python. This package explicitly overrides standard XML parsing behaviors to block entity definitions, external DTDs, and recursive entities by default.

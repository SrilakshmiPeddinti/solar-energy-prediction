# Sentinel Security Journal

## 2026-03-04 - XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) in SAML/SSO Assertion Verification
**Vulnerability:** The SAML token/XML parsing logic in `sso_idp.py` did not perform any validation of the XML assertion format, and when integrating standard XML parsers (like Python's `xml.etree.ElementTree` or `lxml`), standard configurations are vulnerable to XXE injection and Billion Laughs denial-of-service attacks.
**Learning:** Legacy mockups or naive implementations of SSO assertion processing often skip secure parsing, exposing the application to XXE if later parsed with insecure standard library configurations.
**Prevention:** Always use the `defusedxml` package when parsing XML payloads in Python, which disables entity resolution and external DTD execution by default, and validate all associated user input such as email format with strict regular expressions.

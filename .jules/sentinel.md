## 2026-08-07 - Secure SAML SSO Assertion Parsing with defusedxml
**Vulnerability:** mock SSO authentication logic in `sso_idp.py` validated SAML XML responses with a simple string check, but was highly susceptible to XML External Entity (XXE) and Billion Laughs XML entity expansion attacks if fully integrated or parsed using standard Python `xml.etree.ElementTree`.
**Learning:** The codebase lacked explicit security enforcement libraries during mock/stub phases of SAML processing, exposing developers to unsafe XML API patterns when expanding standard logic.
**Prevention:** Force standard XML inputs in authentication modules to parse through `defusedxml` to proactively deny standard entity expansions and external DTD reference structures.

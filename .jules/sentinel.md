# Sentinel Security Journal

## 2026-08-06 - SAML Assertion XML Parsing Vulnerability (XXE & Billion Laughs)
**Vulnerability:** Incoming SAML XML responses (e.g. from Okta, Azure AD) in `SSOIdPFederationManager.authenticate_saml_assertion` were parsed as raw strings or standard Python XML libraries without proper constraints, leaving the identity provider integration open to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) DoS attacks.
**Learning:** Legacy SAML systems often ingest external XML documents. Standard XML libraries (`xml.etree.ElementTree`) are vulnerable by default because they resolve external entities. `defusedxml` is the industry-standard drop-in replacement that disallows dangerous entity expansion and external references.
**Prevention:** Always use the `defusedxml` package when parsing untrusted XML inputs across all modules, and wrap parsing calls in try-except blocks to catch EntitiesForbidden exceptions and safely fail-closed (returning unauthorized/unauthenticated results) rather than leaking internal details or crashing the app.

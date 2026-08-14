## 2026-03-30 - Prevent XXE and XML Entity Expansion in SAML Response Parsing
**Vulnerability:** Untrusted XML SAML assertions parsed without restricting external entity resolution or recursive entity expansion (Billion Laughs attack).
**Learning:** In federated SSO implementations, accepting arbitrary XML strings for SAML parsing can lead to file disclosure (XXE) or denial of service if standard XML parsers resolve external entities or expand nested entities.
**Prevention:** Always use `defusedxml.ElementTree.fromstring` to parse XML payloads in security authentication modules.

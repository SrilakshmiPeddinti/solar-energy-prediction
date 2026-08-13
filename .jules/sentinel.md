# Sentinel's Journal - Critical Security Learnings

## 2026-08-13 - SQL Injection in Row-Level Security (RLS) Query Filters
**Vulnerability:** The multi-tenant workspace manager was generating row-level security (RLS) query filters (`WHERE tenant_id = '{tenant_id}'`) directly via string interpolation. An unvalidated or hostile `tenant_id` could result in RLS bypass/SQL injection, allowing a tenant to access other tenants' isolated workspaces.
**Learning:** Dynamic query filters constructed on behalf of tenant contexts are highly sensitive security parameters. Relying on implicit trust of inputs to internal isolation layers leaves the platform open to critical authorization bypass vectors.
**Prevention:** Always strictly validate tenant identifiers at boundary points or before RLS generation. Enforce that `tenant_id` adheres to a strict regex pattern (e.g. `^[a-zA-Z0-9_-]+$`) consisting only of alphanumeric characters, hyphens, and underscores.

## 2026-08-13 - XML Vulnerability (XXE / Billion Laughs) in SAML Assertions
**Vulnerability:** SAML 2.0 assertions were validated by checking string length and characters, but are parsed using standard XML parsing packages or libraries. Standard XML libraries are vulnerable to XML External Entity (XXE) injection and XML Entity Expansion (Billion Laughs) attacks, potentially leading to local file inclusion (LFI) or denial of service (DoS).
**Learning:** Checking the basic structure or content of XML assertions prior to parsing is insufficient. If a parser resolves entities or references, the platform is vulnerable even with schema validations or length checks in place.
**Prevention:** Always use secure-by-default XML parsing libraries, such as the `defusedxml` package, to safely parse XML payloads and disable entity/external reference resolution.

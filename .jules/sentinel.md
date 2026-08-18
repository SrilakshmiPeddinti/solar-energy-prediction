## 2026-08-18 - RLS Filter SQL Injection and SAML XXE Defense
**Vulnerability:** Row-level security (RLS) filters built using string interpolation on `tenant_id` without input validation permitted SQL injection. Additionally, SAML XML responses parsed without `defusedxml` were susceptible to XXE attacks.
**Learning:** Security features in data/multi-tenant platforms often process untrusted inputs (tenant IDs, SAML assertions) directly in database or parsing engines.
**Prevention:** Always validate `tenant_id` against strict regex `^[A-Za-z0-9_-]+$` before interpolation, and parse XML payloads using `defusedxml.ElementTree`.

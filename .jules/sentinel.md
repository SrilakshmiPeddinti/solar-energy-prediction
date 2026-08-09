# Sentinel Journal

## 2026-08-09 - [SAML XML XXE & Multi-Tenant SQL Injection]
**Vulnerability:** The SAML assertion token validation was vulnerable to XML External Entity (XXE) and XML Entity Expansion (Billion Laughs) attacks because assertions were parsed without using secure XML parser libraries like `defusedxml`. Furthermore, multi-tenant row-level security (RLS) filters were constructed by directly interpolating raw strings, potentially leading to SQL injection in backend databases.
**Learning:** Checking string length or basic patterns in raw XML strings is insufficient to guarantee security. Additionally, row-level queries are vulnerable to SQL injection if input values like `tenant_id` are not properly validated or parameterized, even if the database layer enforces row-level policies.
**Prevention:** Always use `defusedxml.ElementTree` instead of standard `xml.etree` or simple string checks for untrusted XML inputs. Strictly validate tenant identifiers using character whitelists (e.g., alphanumeric and safe delimiters `-`, `_`) to ensure RLS predicate queries cannot be hijacked.

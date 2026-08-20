## 2026-03-29 - Prevent SQL Injection in Multi-Tenant Row-Level Security Filters
**Vulnerability:** Unsanitized `tenant_id` string passed directly into raw SQL filter `WHERE tenant_id = '{tenant_id}'` in `MultiTenantWorkspaceManager`.
**Learning:** Raw string formatting in database queries or RLS filter predicates creates severe SQL injection risks allowing cross-tenant data access if inputs are not strictly validated.
**Prevention:** Strictly validate `tenant_id` to allow only alphanumeric characters, hyphens, and underscores (`^[a-zA-Z0-9_-]+$`) prior to query generation, or use parameterized queries.

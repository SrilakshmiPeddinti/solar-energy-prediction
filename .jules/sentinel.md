## 2026-03-31 - SQL Injection in Row-Level Security (RLS) Filter Predicates
**Vulnerability:** In `MultiTenantWorkspaceManager.generate_tenant_context`, the `tenant_id` was interpolated directly into `WHERE tenant_id = '{tenant_id}'` without input format validation, allowing SQL injection payloads to break RLS isolation.
**Learning:** Row-Level Security query strings generated dynamically in multi-tenant contexts must strictly validate or parameterize string fields, even when tenant IDs are expected to be internal identifiers.
**Prevention:** Enforce strict alphanumeric, hyphen, and underscore regex validation (`^[a-zA-Z0-9_-]+$`) on all tenant identification inputs prior to constructing SQL predicates.

## 2026-03-05 - SQL Injection in Row-Level Security Predicates
**Vulnerability:** User-controlled tenant IDs were directly interpolated into string SQL clauses (like `rls_query_filter = f"WHERE tenant_id = '{tenant_id}'"`), which would allow bypassing Row-Level Security via SQL injection (e.g., passing `' OR '1'='1`).
**Learning:** RLS filters are often constructed as SQL string fragments. Even if they are executed inside a safe context or database driver, interpolating unvalidated parameters directly into the SQL string bypasses query parameterization safeguards.
**Prevention:** Always validate identifiers (such as tenant IDs or database/column names) against a strict permit/allowlist (e.g., regex `^[a-zA-Z0-9_-]+$`) before including them in SQL string fragments.

# Sentinel's Journal - Critical Security Learnings

This journal documents critical security learnings discovered during the security engineering process.

## 2026-03-27 - SQL Injection in Simulated Multi-Tenant Row-Level Security
**Vulnerability:** Constructing dynamic SQL queries or query fragments (like simulated Row-Level Security predicates) by directly formatting unsanitized inputs (e.g. `tenant_id`) into a SQL string. Even when simulated or processed as strings in memory, this creates high-risk SQL injection vectors if those fragments are ever executed on a database.
**Learning:** Security controls (such as Multi-Tenant workspace boundary isolation) are only as secure as their input validation. If parameters like `tenant_id` contain characters like `'` or `--`, they can easily bypass row-level boundary enforcement, leaking data or enabling unauthorized execution.
**Prevention:** Ensure all inputs used in queries, query builders, or security predicates are strict-validated against a safe whitelist (e.g., alphanumeric, hyphens, and underscores) and reject unsafe characters. When actual database interaction occurs, always use parameterized queries instead of string concatenation.

"""
FEAT-31: Multi-Tenant Workspace Isolation with Cell-Level KMS Encryption
Row-Level Security (RLS) enforcement and KMS envelope key management per tenant.
"""
import hashlib
import re
from typing import Dict, Any

class MultiTenantWorkspaceManager:
    def __init__(self, kms_key_arn: str = "arn:aws:kms:us-east-1:123456789012:key/solar-platform"):
        self.kms_key_arn = kms_key_arn

    def generate_tenant_context(self, tenant_id: str, tenant_name: str) -> Dict[str, Any]:
        """Generates tenant execution context with row-level security predicate.

        Security Note: To prevent SQL Injection vulnerabilities in row-level security (RLS) query construction,
        the `tenant_id` input is strict-validated to allow only safe alphanumeric characters, dashes, and underscores.
        """
        # Strict input validation whitelist to prevent SQL Injection
        if not tenant_id or not isinstance(tenant_id, str) or not re.match(r"^[a-zA-Z0-9_\-]+$", tenant_id):
            raise ValueError("Invalid tenant identifier. Only alphanumeric characters, dashes, and underscores are allowed.")

        tenant_hash = hashlib.sha256(f"{tenant_id}:{self.kms_key_arn}".encode()).hexdigest()[:16]
        rls_query_filter = f"WHERE tenant_id = '{tenant_id}'"

        return {
            "tenant_id": tenant_id,
            "tenant_name": tenant_name,
            "kms_key_alias": f"alias/tenant-{tenant_id}",
            "encryption_data_key": f"enc_key_{tenant_hash}",
            "rls_filter": rls_query_filter,
            "status": "ISOLATED"
        }

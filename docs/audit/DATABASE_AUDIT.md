# AUREN — Database & Seed Data Audit

## Schema & Migration State
- **Database**: `WeKnora` on `auren-postgres` (`paradedb/paradedb:v0.25.11-pg17`, pgvector + PostGIS).
- **Latest Migration**: `migrations/versioned/000138_enterprise_governance.up.sql` (applied directly to `WeKnora`).
- **Governance Tables**: `departments`, `department_members`, `roles`, `permissions`, `role_permissions`, `user_roles`, `groups`, `group_members`, `document_classifications`, `document_acl`, `access_audit_logs`.

## Actual Row Counts (Verified via `psql`)
| Table | Row Count | Assessment |
|---|---:|---|
| `organizations` | 5 | Seeded & active |
| `users` | 26 | Seeded & active |
| `knowledge_bases` | 13 | Seeded & active |
| `knowledges` | 41 | Seeded via real ingestion API |
| `chunks` | 2,962 | Real Docreader chunks |
| `embeddings` | 2,520 | Real pgvector embeddings |
| `custom_agents` | 15 | Seeded |
| `automations` | 10 | Seeded |
| `departments` | 6 | Seeded (`dept-eng`, `dept-backend`, `dept-ai-infra`, `dept-hr`, `dept-finance`, `dept-legal`) |
| `department_members` | 4 | Seeded |
| `roles` | 6 | 6 system roles |
| `permissions` | 35 | 35 atomic permissions |
| `user_roles` | 4 | Seeded |
| `document_acl` | **0** | **GAP**: Needs realistic allow/deny ACL seed rows for the 41 documents |
| `document_classifications` | **0** | **GAP**: Needs classification seed rows (`public`..`highly_restricted`) |
| `access_audit_logs` | 3 | Minimal; grows automatically once `auren-app` is rebuilt with `FilterAuthorizedSearchResults` |

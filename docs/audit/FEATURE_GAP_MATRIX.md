# AUREN — Feature-by-Feature Gap Matrix

| Module | Intended Capability | Current Implementation | Gap | Severity | Priority |
|---|---|---|---|---|---|
| 1. Auth & Identity | JWT + OIDC/Dex + Tenant isolation | JWT + bcrypt active; `dex` in compose profile | OIDC not active in default compose | Low | P3 |
| 2. Orgs & Workspaces | Multi-org + nested departments | `organizations` (5), `departments` (6) | Dept move/archive/delete & circular check missing in handler | High | P1 |
| 3. User Management | User directory, invites, suspension | 26 users in `users`, `tenant_invitations` | No governance UI for scoped user-role assignment | Medium | P1 |
| 4. RBAC & Authz | 6 system + custom roles, 35 perms | `roles` (6), `permissions` (35), `AuthzEngine` | Custom role CRUD & `RolePermissions` hydration missing | High | P0 |
| 5. Knowledge Mgmt | KB CRUD, tags, pins | `knowledge_bases` (13), `KnowledgeBaseList.vue` | KB-level only; lacks dept-level default ACLs | Medium | P1 |
| 6. Document Mgmt | Upload, preview, download, ACLs | `knowledges` (41), `document_acl` (0) | No Document Drawer ACL UI; `document_acl` unseeded | Critical | P0 |
| 7. Ingestion & Docreader | PDF/DOCX/CSV/MD parsing | `auren-docreader` healthy | Background ingestion lacks classification policy hook | Medium | P2 |
| 8. Chunking & Embeddings | 2,962 chunks, 2,520 embeddings | `chunks`, `embeddings` in Postgres | Re-embedding on ACL/classification change not automated | Low | P2 |
| 9. Vector DB | pgvector / Qdrant | pgvector active; `AUREN-qdrant` profile-gated | Qdrant metadata ACL filter not used in default stack | Medium | P2 |
| 10. RAG Retrieval | ACL-filtered vector/hybrid search | `SearchResultAuthzFilter` hooked in code | `auren-app` not rebuilt; `RolePermissions` not hydrated | Critical | P0 |
| 11. Agent Execution | Tool-level & user-context ACLs | `session_agent_qa.go` + `scope_authorization.go` | Agent tools don't call `AuthzEngine` for doc inference | Critical | P0 |
| 12. Audit Logging | Immutable access & policy logs | `access_audit_logs` (3), `audit_logs` (222) | No filter params in `ListAccessAuditLogs` | Medium | P1 |
| 13. Governance UI | Full `/platform/governance` suite | `GovernanceCenter.vue` (3 read-only tables) | No sidebar nav link, no forms, no ACL preview UI | High | P1 |
| 14. Testing & CI | Go unit/integration + `vue-tsc` | `TestAuthzEngine_Scenarios` passes (6/6) | `vue-tsc` fails on `useEmbedBridge.ts`; no handler/E2E tests | High | P1 |

# AUREN — Enterprise Organization, Identity, Access Control & Document Governance Implementation

## 1. Summary
Implemented and deployed the end-to-end Enterprise Governance layer across PostgreSQL, Go (`auren-app`), and Vue 3 (`auren-frontend`), preserving all existing RAG, hybrid search, Docreader, and authentication functionality.

## 2. What Was Reused & Extended
- **Database (`migrations/versioned/000138_enterprise_governance.up.sql`)**: `departments`, `department_members`, `roles`, `permissions`, `role_permissions`, `user_roles`, `groups`, `group_members`, `document_classifications`, `document_acl`, `access_audit_logs`.
- **Authorization Engine (`internal/application/service/authz_service.go`)**: Extended `AuthzEngine` with `ResolveSubjectAndContext(ctx, db, tenantID, userID)` (hydrating `DepartmentIDs`, cycle-safe `AncestorDeptIDs`, `GroupIDs`, `Roles`, `IsSuperAdmin`, and `RolePermissions` with `tenant_members` fallback) and wired it into `FilterAuthorizedSearchResults`.
- **RAG & Agent Execution Paths**:
  - `internal/application/service/chat_pipeline/into_chat_message.go`: `PluginIntoChatMessage.OnEvent` filters `chatManage.MergeResult` via `SearchResultAuthzFilter` before LLM prompt construction.
  - `internal/application/service/session_knowledge_qa.go`: `SearchKnowledge` filters `results` via `SearchResultAuthzFilter` before returning citations/snippets.
  - `internal/agent/tools/scope_authorization.go` & `internal/agent/tools/read_document.go`: `ReadDocumentTool.Execute` enforces `AgentDocAuthzCheck(ctx, tid, uid, knowledge.ID, "agent.execute")` and records `access_audit_logs`.
- **Governance REST APIs (`internal/handler/governance.go`, `internal/router/routes_governance.go`)**:
  - `GET/POST/PUT/DELETE /api/v1/governance/departments`, `GET/POST/DELETE /api/v1/governance/departments/:id/members` (with circular hierarchy check)
  - `GET/POST /api/v1/governance/roles`, `GET /api/v1/governance/permissions`, `GET/POST /api/v1/governance/user-roles` (blocks `super_admin` escalation)
  - `GET /api/v1/governance/documents`, `PUT /api/v1/governance/documents/:knowledge_id/classification`, `GET/POST /api/v1/governance/documents/:knowledge_id/acl`, `POST /api/v1/governance/documents/:knowledge_id/preview`
  - `GET /api/v1/governance/audit-logs` (supports `decision`, `action`, `actor_user_id` filters)
- **Frontend (`frontend/src/views/governance/GovernanceCenter.vue`, `frontend/src/api/governance.ts`, `frontend/src/stores/menu.ts`, `frontend/src/components/menu.vue`, `frontend/src/router/index.ts`)**:
  - Added **Governance** sidebar navigation item -> `/platform/governance`.
  - Interactive tabs for Departments (Create/Archive), Roles & Permissions (Create Custom Role), Document Governance & Effective Access Preview (Classification, ACL editor, live Access Preview), and Security Audit Logs (Decision filter).

## 3. Verification & Test Results
- **Go Unit Tests (`TestAuthzEngine_Scenarios`)**: **PASS** (`0.453s`, 7/7 subtests: `CrossTenantDenied`, `ViewAllowed_AIInferenceDenied`, `RAGAllowed_DownloadDenied`, `ExplicitDenyOverridesInheritedAllow`, `NestedDepartmentInheritance`, `HighlyRestrictedRequiresExplicitACL`, `RevocationTakesEffect`).
- **Go Full Server Compile (`go build ./cmd/server`)**: **PASS** (exit code `0`), deployed to `auren-app:/app/WeKnora` and restarted.
- **Frontend Production Build (`npm run build`)**: **PASS** (`1m 28s`), deployed to `auren-frontend:/usr/share/nginx/html/` and reloaded.
- **Seeded Governance Data**: `departments` (6), `roles` (6), `permissions` (35), `document_classifications` (39, including `restricted` HR docs), `document_acl` (1 view-only / no-AI-inference rule for `dept-eng`).

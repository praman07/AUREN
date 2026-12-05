# AUREN — Security & Enterprise Readiness Audit

## Implemented Controls
- **Tenant Isolation**: `AuthzEngine.Authorize` (`internal/application/service/authz_service.go:55`) denies any request where `resource.TenantID != 0 && subject.TenantID != resource.TenantID`.
- **Explicit Deny Precedence**: `document_acl` rows with `effect = 'deny'` override all `allow` rules (`authz_service.go:65`).
- **Permission Separation**: `document.view`, `document.download`, `ai.document_inference`, `ai.rag.retrieve`, and `agent.execute` map to independent boolean columns on `document_acl` (`authz_service.go:153-180`).
- **Classification Enforcement**: `restricted` and `highly_restricted` documents require explicit ACL grants for non-SuperAdmin users (`authz_service.go:88`).

## Critical Vulnerabilities & Gaps
1. **[P0] Live `auren-app` Container Not Rebuilt**: The running `auren-app` container predates `GovernanceHandler` and `SearchResultAuthzFilter`. Until rebuilt, RAG retrieval in production does not execute `FilterAuthorizedSearchResults`.
2. **[P0] Agent Tools Bypass Document-Level ACLs**: `internal/agent/tools/search_knowledge.go`, `read_document.go`, and `list_documents.go` check KB-level scope (`scope_authorization.go`) rather than `AuthzEngine` per-document `agent.execute` / `ai.document_inference` permissions.
3. **[P0] Incomplete `AuthzEvalContext` Hydration**: `NewGovernanceHandler` (`internal/handler/governance.go:24`) populates `DepartmentIDs` but leaves `AncestorDeptIDs` and `RolePermissions` empty, causing `default_deny` for documents without explicit `document_acl` rows.
4. **[P1] Privilege Escalation Guard Missing on Role/ACL Mutation**: `UpsertDocumentACL` and `AddDepartmentMember` in `internal/handler/governance.go` rely on `g.Admin()` middleware but do not verify whether a Department Admin is scoped only to their own department.

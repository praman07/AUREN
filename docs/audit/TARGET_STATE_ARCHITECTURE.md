# AUREN — Target-State Architecture

## System Boundaries
1. **Presentation Layer (`frontend/src/`)**: Vue 3 + TDesign UI consuming `/api/v1/*`. Never acts as a security boundary.
2. **API & RBAC Middleware (`internal/router/`, `internal/handler/`)**:
   - JWT authentication derives `TenantID` and `UserID` from verified tokens (`types.TenantIDContextKey`, `types.UserIDContextKey`).
   - `rbacGuards` enforces workspace role baselines (`Viewer`, `Contributor`, `Admin`).
   - `GovernanceHandler` exposes `/api/v1/governance/*` for departments, roles, document ACLs, access previews, and audit logs.
3. **Centralized Authorization Authority (`internal/application/service/authz_service.go`)**:
   - Single `AuthzEngine.Authorize(ctx, subject, action, resource, evalCtx)` entrypoint.
   - Precedence: `tenant_isolation` -> `document_acl_deny` -> `document_acl_allow` -> `classification_policy` -> `rbac_role` -> `default_deny`.
4. **RAG & Agent Execution Layer (`session_knowledge_qa.go`, `session_agent_qa.go`, `chat_pipeline/`, `internal/agent/tools/`)**:
   - Every retrieval path (vector, keyword, hybrid) and agent tool (`search_knowledge`, `read_document`, `list_documents`) must filter through `AuthzEngine` before LLM prompt assembly or citation emission.
5. **Data & Vector Layer (`auren-postgres` + `auren-docreader` + `auren-redis`)**:
   - PostgreSQL 17 with `pgvector` and `PostGIS` stores relational governance, chunks, and embeddings; Qdrant/Milvus/Weaviate are optional profile-gated backends in `docker-compose.yml`.

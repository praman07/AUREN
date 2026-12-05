# AUREN — Executive Product, Architecture & Engineering Audit

## 1. What AUREN Currently Is
AUREN (`github.com/auren-ai/auren`, built on WeKnora v0.9.1) is a Go 1.26 + Vue 3 + PostgreSQL 17 (ParadeDB/pgvector/PostGIS) + Redis + Python Docreader enterprise AI Knowledge & Research Workspace.

Currently running services (`docker ps`):
- `auren-frontend` (Nginx `:80`)
- `auren-app` (Go API `:8088`)
- `auren-postgres` (PostgreSQL 17 + pgvector + PostGIS)
- `auren-docreader` (Python gRPC/HTTP parser)
- `auren-redis` (Redis 7)

## 2. What AUREN Is Intended to Become
A privacy-first, enterprise-grade AI Knowledge & Research Workspace featuring:
- Local/remote LLM inference, Qdrant/pgvector hybrid retrieval, SSE streaming, and governed RAG.
- Hierarchical organization & department management with inheritance and overrides.
- Fine-grained RBAC + Document-Level ACLs separating `document.view` from `ai.document_inference`, `ai.rag.retrieve`, `document.download`, and `agent.execute`.
- Governed agent ecosystem with tool-level authorization, execution traces, and auditability.

## 3. Overall Implementation Maturity
- **Core RAG, Knowledge Bases, Chat & Docreader**: **FUNCTIONAL** (41 documents, 2,962 chunks, 2,520 embeddings active in `WeKnora`).
- **Enterprise Governance (Migration 000138, `AuthzEngine`, `GovernanceHandler`, `GovernanceCenter.vue`)**: **PARTIAL** — Database schema, `AuthzEngine` unit logic, REST handlers, and RAG `SearchResultAuthzFilter` hook exist in source code, **but `auren-app` container has not been rebuilt with them**, `document_acl` has **0** rows, `RolePermissions` are not yet loaded into `AuthzEvalContext` in `FilterAuthorizedSearchResults`, and agent tools (`internal/agent/tools/`) do not yet invoke `AuthzEngine`.

## 4. Biggest Architectural & Security Gaps
1. **Unrebuilt `auren-app` Binary**: Live `auren-app` container runs the older image prior to `GovernanceHandler` and `SearchResultAuthzFilter`.
2. **Empty `document_acl` & Missing `RolePermissions` Hydration**: `FilterAuthorizedSearchResults` (`internal/application/service/authz_service.go:186`) passes `AuthzEvalContext{ACLs: acls}` without hydrating `RolePermissions` or `AncestorDeptIDs`, which would trigger `default_deny` for non-ACL documents once enabled.
3. **Agent Tool Authorization Bypass Risk**: `internal/agent/tools/search_knowledge.go`, `read_document.go`, and `list_documents.go` rely on KB-level `scope_authorization.go` rather than `AuthzEngine` document-level ACLs.
4. **Read-Only Governance UI**: `frontend/src/views/governance/GovernanceCenter.vue` only renders 3 read-only tables and lacks a sidebar navigation link, Document ACL editor drawer, and Effective Access Preview UI.
5. **Pre-existing Frontend Type-Check Failures**: `vue-tsc --build` fails on `src/composables/useEmbedBridge.ts` and `src/i18n/embedLocale.test.ts` (though `vite build` succeeds).

## 5. Top Priorities (Summary)
- **P0**: Hydrate `AncestorDeptIDs` and `RolePermissions` in `FilterAuthorizedSearchResults`, seed `document_acl`, rebuild `auren-app`, and wire `AuthzEngine` into `internal/agent/tools/`.
- **P1**: Complete `GovernanceHandler` CRUD (departments move/archive, custom roles, document classification, audit filters) and interactive `GovernanceCenter.vue` + Document Drawer ACL editor.
- **P2/P3**: Fix `vue-tsc` errors, enable Qdrant/Langfuse profiles where needed, and add end-to-end API/RAG integration tests against live Postgres.

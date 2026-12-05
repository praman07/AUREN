# AUREN — Prioritized Implementation Roadmap

## P0 — Critical (Security & Core Execution Path)
1. **Hydrate `AncestorDeptIDs` & `RolePermissions` in `SearchResultAuthzFilter`** (`internal/handler/governance.go`, `authz_service.go`) — *Complexity: M*. Prevents unintended `default_deny` on non-ACL docs and enables full department inheritance in live RAG.
2. **Separate `ai.rag.retrieve` vs `ai.document_inference`** (`session_knowledge_qa.go:949` vs `into_chat_message.go:47`) — *Complexity: S*.
3. **Integrate `AuthzEngine` into Agent Tools** (`internal/agent/tools/search_knowledge.go`, `read_document.go`, `list_documents.go`) — *Complexity: L*. Enforces `agent.execute` and invoking-user document ACLs.
4. **Seed `document_acl` & `document_classifications` + Rebuild `auren-app`** (`docker compose -p weknora build app && up -d app`) — *Complexity: M*. Activates live governance endpoints and RAG filtering.

## P1 — Core Product (Complete Governance Workflows)
5. **Complete `GovernanceHandler` CRUD & Privilege Escalation Guards** (`internal/handler/governance.go`) — *Complexity: L*. Add dept update/move/archive (with cycle detection), custom role CRUD, role-permission matrix, and scoped Dept Admin checks.
6. **Interactive `GovernanceCenter.vue` + Sidebar Link + Document Drawer ACL Editor** (`frontend/src/views/governance/`, `frontend/src/components/menu.vue`) — *Complexity: L*.
7. **Governance Handler & RAG/Agent Security Integration Tests** — *Complexity: M*.

## P2 — Enterprise Capabilities
8. **Audit Log Filtering & Export** (`ListAccessAuditLogs` query filters + CSV/JSON export) — *Complexity: M*.
9. **Fix Pre-existing `vue-tsc` Errors** (`useEmbedBridge.ts`, `embedLocale.test.ts`) — *Complexity: S*.

## P3 — Product Maturity
10. **Qdrant Metadata ACL Filtering & Langfuse Observability Profile** — *Complexity: L*.

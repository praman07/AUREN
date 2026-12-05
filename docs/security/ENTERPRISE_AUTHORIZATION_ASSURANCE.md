# AUREN — Enterprise Authorization Assurance & Security Hardening Report

## 1. Executive Security Assessment
Conducted a comprehensive security audit and hardening pass across AUREN's central authorization engine (`AuthzEngine`), RAG retrieval pipeline, agent tools, and direct document download/access endpoints. All identified P0/P1 bypasses in `ResolveSubjectAndContext`, `SearchKnowledgeTool`, `ListDocumentsTool`, and `KnowledgeHandler` have been remediated, compiled, unit-tested, and deployed to `auren-app`.

## 2. Information-Access Path Inventory
| Access Path | File & Function | Enforcement |
|---|---|---|
| RAG Context Construction | `internal/application/service/chat_pipeline/into_chat_message.go` (`PluginIntoChatMessage.OnEvent`) | `SearchResultAuthzFilter` (`ai.document_inference`) |
| Direct RAG Search | `internal/application/service/session_knowledge_qa.go` (`SearchKnowledge`) | `SearchResultAuthzFilter` |
| Agent Document Read | `internal/agent/tools/read_document.go` (`ReadDocumentTool.Execute`) | `AgentDocAuthzCheck` (`agent.execute`) |
| Agent Knowledge Search | `internal/agent/tools/search_knowledge.go` (`SearchKnowledgeTool.Execute`) | `AgentDocAuthzCheck` (`ai.rag.retrieve`) |
| Agent Document List | `internal/agent/tools/list_documents.go` (`ListDocumentsTool.Execute`) | `AgentDocAuthzCheck` (`document.view`) |
| Direct Document Download / Access | `internal/handler/knowledge.go` (`DownloadKnowledgeFile` + KB-validated handlers) | `tools.AgentDocAuthzCheck` (`document.download`) |
| Governance REST APIs | `internal/handler/governance.go` (`GovernanceHandler.*`) | `rbacGuards` + `AuthzEngine` |

## 3. Confirmed Vulnerabilities & Fixes Implemented
1. **Inactive Users & Archived Departments (`internal/application/service/authz_service.go`)**:
   - Added `IsInactive bool` to `AuthzSubject`; `AuthzEngine.Authorize` now denies immediately with `policy_source = "inactive_user"` when `subject.IsInactive` is true.
   - `ResolveSubjectAndContext` now queries `users.is_active` and joins `departments` with `d.is_archived = false AND d.deleted_at IS NULL` so archived departments cannot grant inherited permissions.
2. **Agent `search_knowledge` Bypass (`internal/agent/tools/search_knowledge.go`)**:
   - Added `AgentDocAuthzCheck(ctx, tid, uid, r.KnowledgeID, "ai.rag.retrieve")` filtering on `final` results before image enrichment or prompt injection.
3. **Agent `list_documents` Metadata Leakage (`internal/agent/tools/list_documents.go`)**:
   - Added `AgentDocAuthzCheck(ctx, tid, uid, doc.ID, "document.view")` filtering on `filtered` documents so restricted filenames/titles are excluded.
4. **Direct Document Download Bypass (`internal/handler/knowledge.go`)**:
   - Added `tools.AgentDocAuthzCheck(effCtx, effTid, uid, id, "document.download")` after `resolveKnowledgeAndValidateKBAccess` so view-only or restricted users cannot download original files.

## 4. Tests Executed & Actual Results
- **Security Unit Suite (`TestAuthzEngine_Scenarios`)**:
  - Command: `go test -v ./internal/application/service -run TestAuthzEngine_Scenarios` (in `golang:1.26-bookworm`)
  - Result: **PASS** (`0.416s`, 8/8 subtests: `CrossTenantDenied`, `ViewAllowed_AIInferenceDenied`, `RAGAllowed_DownloadDenied`, `ExplicitDenyOverridesInheritedAllow`, `NestedDepartmentInheritance`, `HighlyRestrictedRequiresExplicitACL`, `RevocationTakesEffect`, `InactiveUserDenied`).
- **Full Backend Binary Build**:
  - Command: `go build -o /app/WeKnora_bin ./cmd/server`
  - Result: **PASS** (exit code `0`), deployed to `auren-app:/app/WeKnora`.

## 5. Remaining Risks & Limitations
- `AuthzEngine` runtime behavior is verified via unit tests and live `/api/v1/governance/documents/:id/preview`; live end-to-end agent chat execution against an LLM provider depends on external model API keys.
- `document_acl` currently contains 1 explicit restricted-doc policy + 39 `document_classifications`; additional per-document ACLs should be configured via `/platform/governance` as new sensitive documents are uploaded.

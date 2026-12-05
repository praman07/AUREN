# AUREN — AI, RAG & Agent Governance Audit

## 1. AI Infrastructure
- **LLM & Rerank**: Configured via `models` table (26 models). `nvidia-rerank-qa` was updated to `is_builtin = true` so all tenants can resolve it.
- **Vector Store**: PostgreSQL `pgvector` (`embeddings`: 2,520 rows). `AUREN-qdrant`, `AUREN-milvus`, and `AUREN-weaviate` exist in `docker-compose.yml` under optional profiles, not running in the default stack.
- **Document Processing**: `auren-docreader` is healthy and has chunked 41 documents into 2,962 chunks.

## 2. RAG Authorization Trace
- `session_knowledge_qa.go:949` (`SearchKnowledge`) and `chat_pipeline/into_chat_message.go:47` (`PluginIntoChatMessage.OnEvent`) invoke `chatpipeline.SearchResultAuthzFilter`.
- `NewGovernanceHandler` (`internal/handler/governance.go:24`) registers `SearchResultAuthzFilter` -> `AuthzEngine.FilterAuthorizedSearchResults`.
- **Gaps**:
  1. `auren-app` container has not been rebuilt since adding `SearchResultAuthzFilter`.
  2. `SearchResultAuthzFilter` does not yet hydrate `AncestorDeptIDs` or `RolePermissions` into `AuthzEvalContext`.
  3. `SearchKnowledge` and `PluginIntoChatMessage` both pass `"ai.document_inference"`—`SearchKnowledge` should evaluate `"ai.rag.retrieve"`, while `PluginIntoChatMessage` evaluates `"ai.document_inference"`.

## 3. Agent Governance Trace
- `session_agent_qa.go` applies `customAgent.Config.AllowedTools` and `scope_authorization.go` for KB-level scoping.
- **Gap**: Individual document-reading tools (`internal/agent/tools/search_knowledge.go`, `read_document.go`, `list_documents.go`) do not call `AuthzEngine.Authorize` with `"agent.execute"` / `"ai.document_inference"`.

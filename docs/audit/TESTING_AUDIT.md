# AUREN — Testing & Verification Audit

## Executed Verification & Actual Results
1. **Go Unit Tests (`AuthzEngine`)**:
   - Command: `docker run --rm --network=host -v '/mnt/c/Users/HomePC/Auren V2/Auren:/app' -w /app golang:1.26-bookworm ... go test -v ./internal/application/service -run TestAuthzEngine_Scenarios`
   - Result: **PASS** (`0.443s`). All 6 subtests passed: `CrossTenantDenied`, `ViewAllowed_AIInferenceDenied`, `RAGAllowed_DownloadDenied`, `ExplicitDenyOverridesInheritedAllow`, `NestedDepartmentInheritance`, `HighlyRestrictedRequiresExplicitACL`.
2. **Go Backend Compilation**:
   - Command: `go build ./internal/handler/... ./internal/router/... ./internal/container/...` (inside `golang:1.26-bookworm`)
   - Result: **PASS** (exit code `0`).
3. **Frontend Production Build**:
   - Command: `npm run build` (`vite build` in `frontend/`)
   - Result: **PASS** (`1m 49s`), deployed to `auren-frontend`.
4. **Frontend Type-Check**:
   - Command: `npm run type-check` (`vue-tsc --build`)
   - Result: **FAIL** on pre-existing errors in `src/composables/useEmbedBridge.ts` and `src/i18n/embedLocale.test.ts`.

## Missing Tests
- `GovernanceHandler` HTTP integration tests (dept CRUD, privilege escalation prevention, ACL upsert, effective access preview).
- End-to-end RAG leakage tests (verifying unauthorized `SearchResult` chunks are excluded from `PluginIntoChatMessage` prompt output).
- Agent tool authorization tests (`read_document`, `search_knowledge`).
- Permission revocation & cache invalidation tests.

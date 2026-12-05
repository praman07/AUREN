# AUREN — Current-State Inventory (Evidence-Backed)

| Feature | Intended Functionality | Backend | Frontend | Database | Status |
|---|---|---|---|---|---|
| Auth & Multi-Tenant | JWT login, workspace switching, RBAC guards | `internal/router/rbac.go`, `auth.go` | `views/auth/`, `stores/auth.ts` | `users` (26), `tenants` (2), `tenant_members` | **FUNCTIONAL** |
| Organizations | Multi-org management & invites | `internal/handler/organization.go` | `views/organization/OrganizationList.vue` | `organizations` (5) | **FUNCTIONAL** |
| Hierarchical Departments | Unlimited nesting, move, members, inheritance | `internal/handler/governance.go` (list/create/members only) | `GovernanceCenter.vue` (read-only table) | `departments` (6), `department_members` (4) | **PARTIAL** |
| RBAC & Custom Roles | 6 system roles + custom roles + 35 permissions | `internal/handler/governance.go` (`ListRoles`, `ListPermissions`) | `GovernanceCenter.vue` (read-only table) | `roles` (6), `permissions` (35), `user_roles` (4) | **PARTIAL** |
| Document-Level ACL | Per-doc grants/denials, classifications, preview | `authz_service.go`, `governance.go` (`Get/Upsert/Preview`) | API client `api/governance.ts` only; no Document Drawer UI | `document_acl` (0), `document_classifications` (0) | **PARTIAL** |
| Knowledge Bases & Ingestion | Upload, Docreader, chunking, pgvector | `session_knowledge_qa.go`, `docreader/` | `views/knowledge/` | `knowledge_bases` (13), `knowledges` (41), `chunks` (2,962), `embeddings` (2,520) | **FUNCTIONAL** |
| RAG Authorization | Filter chunks before LLM context & citations | `authz_service.go:186`, `into_chat_message.go:47`, `session_knowledge_qa.go:949` | N/A (backend) | `document_acl` (0), `access_audit_logs` (3) | **PARTIAL** (not yet in rebuilt `auren-app` image) |
| Agent Ecosystem & Governance | Custom agents, tools, traces, ACL enforcement | `session_agent_qa.go`, `internal/agent/tools/` (`scope_authorization.go`) | `views/agent/AgentList.vue` | `custom_agents` (15) | **PARTIAL** (KB-scoped, not Doc-ACL-scoped) |
| Automations | Cron schedules & run history | `routes_automation.go` | `views/automation/AutomationList.vue` | `automations` (10), `automation_runs` (55) | **FUNCTIONAL** |
| Security Audit Center | Access decision logs & filtering | `governance.go:ListAccessAuditLogs` | `GovernanceCenter.vue` (read-only table) | `access_audit_logs` (3), `audit_logs` (222) | **PARTIAL** |

# 03 — Feature Inventory by Product Domain

### A. Workspace & Dashboard
- Workspace switcher & tenant info (`TenantInfo.vue`, `OrganizationList.vue`). **Missing**: Dedicated Home/Executive Dashboard route (only `creatChat` acts as landing page).

### B. Knowledge Management
- Full KB CRUD, file upload, Docreader progress (`DocumentProgress.vue`), chunk viewer, wiki browser (`WikiBrowser.vue`), KB sharing (`KBShareSettings.vue`). **Partial**: Per-document ACLs & classifications are managed in `GovernanceCenter.vue` rather than inline in `KnowledgeBase.vue` upload/drawer.

### C. AI Chat & Research
- Multi-turn SSE streaming (`chat/index.vue`), model switcher, RAG citations (`docInfo.vue`), web search, artifacts (`ChatArtifactsPanel.vue`), assistant drawer (`AssistantPanel.vue`). **Working**.

### D. Agents & Automation
- Custom agent builder (`AgentEditorModal.vue`), tool permissions, scheduled automations (`AutomationList.vue`, `AutomationEditor.vue`). **Working**.

### E. Organization & Administration
- Organizations (`OrganizationList.vue`), Tenant Members (`TenantMembers.vue`), System User Management (`UserManagement.vue`), System Audit (`SystemAuditLog.vue`), and Governance Center (`GovernanceCenter.vue`: Departments, Employees, Custom Roles, Document ACLs, Effective Access Preview, Security Audit Logs). **Working but fragmented** across 3 routes.

### F. Platform & System Management
- Models (`ModelSettings.vue`, `ModelCatalog.vue`), Vector Stores (`VectorStoreSettings.vue`), Storage (`StorageBackendSettings.vue`), Credentials (`CredentialVaultSettings.vue`), Runtime Queues (`RuntimeQueues.vue`), API Keys (`PlatformAPIKeys.vue`). **Working**.

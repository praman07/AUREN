# 02 — Page-by-Page Audit

| Route | Page | Purpose | Main Components | Status | UX / Gap Notes |
|---|---|---|---|---|---|
| `/login`, `/register` | Login | Auth & invite registration | `Login.vue` | **Working** | Clean; supports invite tokens |
| `/onboarding/workspace` | Workspace Onboarding | First-time workspace setup | `WorkspaceOnboarding.vue` | **Working** | Workspace-only; does not seed org departments/roles |
| `/platform/creatChat` | New Chat | Start AI chat / select KB & model | `creatChat.vue`, `Input-field.vue` | **Working** | Rich model/KB/agent selector |
| `/platform/chat/:chatid` | Chat Workspace | SSE RAG chat, citations, artifacts | `chat/index.vue`, `botmsg.vue`, `AgentStreamDisplay.vue` | **Working** | Full streaming, citations, tool cards |
| `/platform/knowledge-bases` | Knowledge Bases | KB cards, search, create KB | `KnowledgeBaseList.vue`, `KnowledgeBaseEditorModal.vue` | **Working** | Lacks dept-level default ACL badge |
| `/platform/knowledge-bases/:kbId` | KB Detail | Doc list, upload, chunking, wiki, KB settings | `KnowledgeBase.vue`, `KBShareSettings.vue`, `WikiBrowser.vue` | **Working** | Upload & doc drawer lack inline Document ACL / Classification |
| `/platform/agents` | Agents | Custom agent list & editor | `AgentList.vue`, `AgentEditorModal.vue` | **Working** | Lacks per-agent Document ACL policy view |
| `/platform/automations/:id?` | Automations | Cron workflows & run history | `AutomationList.vue`, `AutomationDetail.vue`, `AutomationEditor.vue` | **Working** | Clean master-detail UI |
| `/platform/toolbox/:section?` | Toolbox | Skills & MCP services | `Toolbox.vue`, `SkillSettings.vue`, `McpSettings.vue` | **Working** | `browserconnection` removed |
| `/platform/organizations` | Organizations | Multi-org list, join, org settings | `OrganizationList.vue`, `OrganizationSettingsModal.vue` | **Working** | Separate from `/platform/governance` |
| `/platform/governance` | Governance Center | Depts, Employees, Roles, Doc ACLs, Preview, Audit | `GovernanceCenter.vue` | **Working** | Consolidated hub; lacks drag-drop dept tree & group/team tab |
| `/platform/settings` | Settings Modal | Models, Retrieval, Members, System Admin, Audit | `Settings.vue` + 20+ sub-views | **Working** | Overloaded modal with 20+ sections |

# AUREN Frontend Feature Inventory

| Route | Feature | Primary Tables |
|---|---|---|
| `/login`, `/register` | Authentication & Onboarding | `users`, `auth_tokens`, `tenants`, `tenant_members` |
| `/platform/knowledge-bases` | Knowledge Base List & Search | `knowledge_bases`, `knowledges`, `knowledge_tags`, `user_kb_pins` |
| `/platform/knowledge-bases/:kbId` | Document List, Chunks, Ingestion | `knowledges`, `chunks`, `embeddings`, `knowledge_processing_spans` |
| `/platform/creatChat`, `/platform/chat/:chatid` | AI Chat, RAG Citations, Artifacts | `sessions`, `messages`, `message_artifacts`, `message_suggestion_sets` |
| `/platform/agents` | Custom Agents & Tool Permissions | `custom_agents`, `agent_prompts`, `agent_shares`, `agent_grants` |
| `/platform/automations/:automationId?` | Scheduled Automations & Run History | `automations`, `automation_runs` |
| `/platform/organizations` | Multi-Tenant Organizations & Invites | `organizations`, `organization_tenant_members`, `organization_join_requests` |
| `/platform/toolbox/:section?` | Toolbox, MCP Services, Skills | `mcp_services`, `mcp_endpoints`, `tenant_skills` |
| `/platform/settings` | Models, Users, API Keys, Audit Logs, Storage | `models`, `users`, `tenant_api_keys`, `audit_logs`, `storage_backends`, `system_settings` |

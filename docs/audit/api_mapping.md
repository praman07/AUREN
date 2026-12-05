# AUREN API Mapping

| Feature | API Prefix (`internal/router/`) | Route File |
|---|---|---|
| Auth & Tenants | `/api/v1/auth`, `/api/v1/tenants` | `routes_auth_tenant.go` |
| Knowledge Bases & Docs | `/api/v1/knowledge-bases`, `/api/v1/knowledge` | `routes_knowledge.go` |
| Chat & Sessions | `/api/v1/sessions`, `/api/v1/messages` | `routes_chat.go` |
| Agents, Orgs, Skills | `/api/v1/agents`, `/api/v1/organizations`, `/api/v1/skills` | `routes_agent.go` |
| Automations | `/api/v1/automations` | `routes_automation.go` |
| MCP Endpoints | `/api/v1/mcp-services`, `/api/v1/mcp-endpoints` | `routes_mcp_endpoint.go` |
| Memory & Audit | `/api/v1/memory`, `/api/v1/tenants/:id/audit-log` | `routes_memory.go` |
| Infra & Models | `/api/v1/models`, `/api/v1/system` | `routes_infra.go` |

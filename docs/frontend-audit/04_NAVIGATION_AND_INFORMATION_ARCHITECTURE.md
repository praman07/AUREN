# 04 — Navigation & Information Architecture

## Current Sidebar (`frontend/src/stores/menu.ts` & `components/menu.vue`)
- **Top Menu (`TOP_MENU_PATHS`)**: `creatChat`, `knowledge-bases`, `artifacts`, `agents`, `automations`, `toolbox`, `organizations`, `governance`, `settings`.
- **Bottom Menu**: `logout`.

## Structural Observations
1. **Settings Modal Overload**: `/platform/settings` opens a modal containing 20+ unrelated sections (Personal Profile, Workspace Members, Model Providers, Vector Store, System Admin, Audit Log).
2. **Admin Fragmentation**: User management appears in **3 places** (`TenantMembers.vue`, `UserManagement.vue`, and `GovernanceCenter.vue` Employees tab). Audit logs appear in **2 places** (`SystemAuditLog.vue` and `GovernanceCenter.vue`).

## Recommended Enterprise IA
- **Workspace**: New Chat, Knowledge Bases, Artifacts
- **Automation**: Agents, Automations, Toolbox (Skills & MCP)
- **Organization & Governance**: Organizations, Governance Center (Departments, Employees, Roles, Document Access, Security Activity)
- **Settings**: Personal Preferences (Profile, Theme) vs Workspace/System Settings (Models, Storage, Queues, API Keys)

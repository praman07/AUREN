# 08 — Missing Features & Redundancies

## Redundancies
1. **Employee / User Management in 3 Places**: `TenantMembers.vue` (Settings), `UserManagement.vue` (System Admin), and `GovernanceCenter.vue` (Employees tab).
2. **Audit Logs in 2 Places**: `SystemAuditLog.vue` (`/api/v1/tenants/:id/audit-log`) and `GovernanceCenter.vue` (`/api/v1/governance/audit-logs`).
3. **Unused Legacy Components**: `BrowserConnectionSettings.vue` and `BrowserSearchPreferences.vue` still exist on disk after removing `browserconnection` from `Toolbox.vue`.

## Missing Enterprise Capabilities
1. **Upload-time ACL & Classification Step** inside `KnowledgeBase.vue` upload dialog.
2. **Inline "Manage Access" Drawer** on individual document rows in `KnowledgeBase.vue`.
3. **Groups / Teams UI** (backend `groups` & `group_members` tables exist in migration `000138`, no frontend UI yet).
4. **Job Titles / Designations Field** separate from authorization roles in Employee Directory.
5. **Organization Onboarding Wizard** (starter department/role templates) in `WorkspaceOnboarding.vue`.

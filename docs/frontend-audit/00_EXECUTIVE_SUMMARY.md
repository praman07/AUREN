# AUREN — Frontend Product & UX Audit: Executive Summary

## Scope & Ground Truth
- **Codebase Inspected**: `frontend/src/` (read-only audit).
- **Totals Verified**: **26** route definitions in `frontend/src/router/index.ts`, **168** `.vue` view/sub-view files under `frontend/src/views/`, **98** reusable `.vue` components under `frontend/src/components/`.
- **Design System**: Vue 3 + TypeScript + TDesign (`tdesign-vue-next`) + custom tokens in `frontend/src/assets/theme/theme.css`.

## Key Findings
1. **Strong Core AI & Knowledge Workspace**: Chat (`views/chat/index.vue`), Knowledge Bases (`views/knowledge/KnowledgeBaseList.vue`, `KnowledgeBase.vue`), Agents (`views/agent/AgentList.vue`), Automations (`views/automation/AutomationList.vue`), and Artifacts (`views/artifacts/ArtifactLibrary.vue`) are rich, deeply integrated, and functional.
2. **Fragmented Administration**: Workspace/Org/System/Governance administration is split across **4 separate surfaces**:
   - `/platform/organizations` (`OrganizationList.vue` + `OrganizationSettingsModal.vue`)
   - `/platform/settings` (`Settings.vue` modal with 20+ sections including `TenantMembers.vue`, `UserManagement.vue`, `SystemAuditLog.vue`)
   - `/platform/toolbox/:section?` (`Toolbox.vue` for Skills & MCP)
   - `/platform/governance` (`GovernanceCenter.vue` for Departments, Employees, Roles, Document ACLs, Audit Logs)
3. **Missing Upload-Time & Inline Document ACL UX**: `KnowledgeBase.vue` and `KnowledgeBaseEditorModal.vue` handle document upload and KB sharing (`KBShareSettings.vue`), but do not yet surface per-document classification or ACL configuration inline during upload or in the document reader drawer (currently centralized in `GovernanceCenter.vue`).
4. **TypeScript Debt**: `vue-tsc --build` reports pre-existing type errors in `src/composables/useEmbedBridge.ts` and `src/i18n/embedLocale.test.ts`, while `vite build` succeeds.

# AUREN — Frontend & UX Audit

## Route & Navigation Assessment
- **Existing Routes** (`frontend/src/router/index.ts`): `/platform/knowledge-bases`, `/platform/creatChat`, `/platform/chat/:chatid`, `/platform/agents`, `/platform/automations`, `/platform/organizations`, `/platform/toolbox/:section?` (`skills`, `mcp` — `browserconnection` removed), `/platform/settings`, `/platform/governance`.
- **Deployed State**: `vite build` (`1m 49s`) deployed to `auren-frontend:/usr/share/nginx/html/` and nginx reloaded.

## UX & Integration Gaps
1. **No Sidebar Link to `/platform/governance`**: `frontend/src/components/menu.vue` does not yet render a navigation item for `Governance Center`; users must navigate to `/platform/governance` directly by URL.
2. **Read-Only `GovernanceCenter.vue`**: Currently displays 3 TDesign `<t-table>` tabs (`Departments`, `Roles & Permissions`, `Security Audit Logs`). Missing:
   - Create / Edit / Move / Archive Department modals.
   - Custom Role creation & Permission Matrix editor.
   - Document ACL & Classification Editor inside the Knowledge Base document drawer.
   - Effective Access Preview modal (`previewDocumentAccess` API exists in `api/governance.ts` but has no UI form yet).
   - Audit log filters (by actor, action, decision).
3. **Pre-existing TypeScript Errors**: `vue-tsc --build` reports type errors in `src/composables/useEmbedBridge.ts` and `src/i18n/embedLocale.test.ts` (unrelated to governance, but blocks strict CI `type-check`).

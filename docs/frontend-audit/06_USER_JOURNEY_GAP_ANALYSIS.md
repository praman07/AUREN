# 06 — Critical User Journey Gap Analysis

| # | User Journey | Existing Coverage | Gap |
|---:|---|---|---|
| 1 | Org admin creates organization | `OrganizationList.vue` | Complete |
| 2 | Admin creates nested departments | `GovernanceCenter.vue` (Departments tab) | Complete (drag-drop move optional) |
| 3 | Admin invites employees | `TenantMembers.vue` / `CreateUserDialog.vue` | Invitations live in Settings modal, not Governance Employees tab |
| 4 | Admin assigns depts & roles | `GovernanceCenter.vue` (Manage Members + Assign Role) | Complete |
| 5 | Admin creates custom role | `GovernanceCenter.vue` (Roles tab) | Complete (edit/clone existing custom role UI missing) |
| 6 | Employee uploads document | `KnowledgeBase.vue` | Complete |
| 7 | Employee sets ACL during upload | **Missing** in `KnowledgeBase.vue` upload flow | Must go to Governance Center after upload |
| 8 | Admin edits doc ACLs later | `GovernanceCenter.vue` (Document Access tab) | Missing inline "Manage Access" button in `KnowledgeBase.vue` doc row |
| 9-11 | Search & RAG respects ACLs | `chat/index.vue` + backend `SearchResultAuthzFilter` | Complete |
| 12-13 | Admin previews & revokes access | `GovernanceCenter.vue` (Step 3 Live Check + Remove) | Complete |
| 14 | Admin reviews security audit logs | `GovernanceCenter.vue` (Security Activity) + `SystemAuditLog.vue` | Complete (split across 2 views) |

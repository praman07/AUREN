# 07 — Enterprise Feature Placement Matrix

| Capability | Existing Location | Recommended Location | New or Extension? | Reason |
|---|---|---|---|---|
| Organization management | `OrganizationList.vue` | Keep `/platform/organizations` | Keep | Works well for multi-org switching |
| Department hierarchy & members | `GovernanceCenter.vue` | Keep `/platform/governance` (Tab 1) | Extension (add move/edit modal) | Already integrated |
| Employee directory & invitations | Split (`TenantMembers.vue`, `GovernanceCenter.vue`) | Consolidate into `GovernanceCenter.vue` (Tab 2) | Extension (add Invite button) | Single place for HR/IAM admins |
| Custom roles & permissions | `GovernanceCenter.vue` (Tab 3) | Keep `/platform/governance` (Tab 3) | Extension (add edit/clone role) | Clean separation from job titles |
| Upload-time access config | Missing | `KnowledgeBase.vue` upload modal | Extension | Natural point of document creation |
| Post-upload Manage Access | `GovernanceCenter.vue` (Tab 4) | Keep in `GovernanceCenter.vue` + add `Manage Access` drawer in `KnowledgeBase.vue` | Extension | Contextual access without leaving KB |
| Effective access preview | `GovernanceCenter.vue` (Tab 4 Step 3) | Keep + reuse inside `Manage Access` drawer | Extension | Consistent backend-driven explanation |
| Organization audit logs | Split (`SystemAuditLog.vue`, `GovernanceCenter.vue`) | Keep `GovernanceCenter.vue` (Tab 5) for access/ACL, `SystemAuditLog` for platform admin | Keep | Clear scope boundary |

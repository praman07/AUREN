# 01 — Complete Route Inventory (`frontend/src/router/index.ts`)

| # | Path | Name | Component / Redirect | Auth / Guard |
|---:|---|---|---|---|
| 1 | `/` | — | Redirects to `/platform/creatChat` or `/login` | Public/Redirect |
| 2 | `/login` | `login` | `views/auth/Login.vue` | Public |
| 3 | `/register` | `registerByInvite` | `views/auth/Login.vue` | Public (invite token) |
| 4 | `/onboarding/workspace` | `workspaceOnboarding` | `views/auth/WorkspaceOnboarding.vue` | Auth |
| 5 | `/join` | `joinOrganization` | Redirects `/platform/organizations` | Auth |
| 6 | `/knowledgeBase` | `home` | `views/knowledge/KnowledgeBase.vue` | Auth |
| 7 | `/platform` | `Platform` | `views/platform/index.vue` (layout shell) | Auth |
| 8 | `/platform/tenant` | — | Redirects `/platform/settings?section=tenant` | Auth |
| 9 | `/platform/settings` | `settings` | `SettingsRouteOutlet` (`Settings.vue` modal) | Auth |
| 10 | `/platform/knowledge-bases` | `knowledgeBaseList` | `views/knowledge/KnowledgeBaseList.vue` | Auth |
| 11 | `/platform/knowledge-bases/:kbId` | `knowledgeBaseDetail` | `views/knowledge/KnowledgeBase.vue` | Auth |
| 12 | `/platform/knowledge-search` | — | Redirects `/platform/knowledge-bases` | Auth |
| 13 | `/platform/artifacts` | `artifactLibrary` | `views/artifacts/ArtifactLibrary.vue` | Auth + `settings.sandbox` |
| 14 | `/platform/toolbox/:section?` | `toolbox` | `views/toolbox/Toolbox.vue` (`skills`, `mcp`) | Auth |
| 15 | `/platform/automations/:automationId?` | `automationList` | `views/automation/AutomationList.vue` | Auth |
| 16 | `/platform/agents` | `agentList` | `views/agent/AgentList.vue` | Auth + `agents` |
| 17 | `/platform/integrations` | — | Redirects `/platform/settings?section=integrations` | Auth |
| 18 | `/platform/creatChat` | `globalCreatChat` | `views/creatChat/creatChat.vue` | Auth |
| 19 | `/platform/knowledge-bases/:kbId/creatChat` | `kbCreatChat` | `views/creatChat/creatChat.vue` | Auth |
| 20 | `/platform/chat/:chatid` | `chat` | `views/chat/index.vue` | Auth |
| 21 | `/platform/organizations` | `organizationList` | `views/organization/OrganizationList.vue` | Auth + `organizations` |
| 22 | `/platform/governance` | `governanceCenter` | `views/governance/GovernanceCenter.vue` | Auth |
| 23 | `/platform/system` | — | Redirect `/platform/settings?section=system-global` | Admin |
| 24 | `/platform/system/settings` | `systemSettings` | Redirect `/platform/settings?section=system-global` | Admin |
| 25 | `/platform/system/admins` | `systemAdmins` | Redirect `/platform/settings?section=system-global` | Admin |
| 26 | `/platform/system/queues` | `systemQueues` | Redirect `/platform/settings?section=runtime-queues` | Admin |
| 27 | `/platform/dev/markdown` | `markdownTest` | `views/dev/MarkdownTestPage.vue` | Dev |

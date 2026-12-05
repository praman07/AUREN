# 09 — Recommended Frontend Roadmap (Unimplemented Proposals)

1. **P0 — Inline Document Access**: Add a reusable `DocumentAccessDrawer.vue` component triggered from `KnowledgeBase.vue` document rows ("Manage Access") and upload completion, backed by `/api/v1/governance/documents/:id/*`.
2. **P1 — Consolidate Employee Invites & Designations**: Add "Invite Employee" and job title fields into `GovernanceCenter.vue` Tab 2 (`Employees`), linking to existing invite APIs.
3. **P1 — Role Edit / Clone & Groups Tab**: Support editing custom role permissions and managing `groups` / `group_members` in `GovernanceCenter.vue`.
4. **P2 — Fix `vue-tsc` Type Errors**: Resolve pre-existing TS errors in `src/composables/useEmbedBridge.ts` and `src/i18n/embedLocale.test.ts` so `npm run type-check` passes cleanly in CI.
5. **P3 — Cleanup**: Remove orphaned `BrowserConnectionSettings.vue` / `BrowserSearchPreferences.vue` files if no longer needed.

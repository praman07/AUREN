# 05 — UX & Design System Audit

- **Design Tokens (`frontend/src/assets/theme/theme.css`)**: Well-structured `--td-brand-color` (`#0052d9`), gray scale, spacing, radii, and dark mode overrides.
- **Component Library**: Consistent TDesign (`t-table`, `t-dialog`, `t-tabs`, `t-select`, `t-tag`, `t-alert`, `t-switch`).
- **Inconsistencies Found**:
  1. Legacy CSS still references `PingFang SC`, `Hiragino Sans GB`, `Microsoft YaHei` in `--app-font-family` (`theme.css:1`).
  2. `Settings.vue` uses a full-screen modal for 20+ admin screens instead of a dedicated layout, making deep linking and table-heavy admin work cramped.
  3. `KnowledgeBase.vue` uses custom card/list layouts while `GovernanceCenter.vue` and `OrganizationList.vue` use `t-table`—consistent, but upload modals lack a step-by-step access configuration step.

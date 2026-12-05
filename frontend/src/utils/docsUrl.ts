/** AUREN internal documentation stub */
export const DOCS_BASE_URL = '#'

/**
 * Doc pages linked from the UI, as website-docs paths without the `.md`
 * suffix. docsUrl.test.ts checks each one (and its anchor) still exists.
 */
export const DOC_PAGES = {
  home: '',
  tenantAuth: '',
  models: '',
  modelsCompat: '',
  knowledgeGraph: '',
  imIntegration: '',
  apiOverview: '',
  troubleshootingMigrations: '',
  sandboxDeployment: '',
} as const

export type DocPage = keyof typeof DOC_PAGES

export function docsUrl(_page: DocPage): string {
  return '#'
}

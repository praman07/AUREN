/**
 * vue-i18n's built-in plural rule only distinguishes "one" and "other".
 * Since we only support en-US, no custom plural rules are needed.
 */
export const pluralRules: Record<string, (choice: number, choicesLength: number) => number> = {}
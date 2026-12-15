// test.ts — the shared fixture: ONE signed-in browser per worker (`s`), reused by every test in the file, plus `page` = its page.
import { test as base, expect } from 'playwright/test';
import { boot, type Session } from './boot.js';
export const test = base.extend<{ page: import('playwright/test').Page }, { s: Session }>({
  s: [async ({}, use) => { const s = await boot('/customers'); await use(s); await s.browser.close(); }, { scope: 'worker' }],
  page: async ({ s }, use) => { await use(s.page); },
});
export { expect };

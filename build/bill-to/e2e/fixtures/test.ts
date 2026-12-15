// test.ts — the shared fixture: ONE signed-in browser per worker (`s`), reused by every test in the file, plus `page` = its page.
import { test as base, expect } from 'playwright/test';
import { boot, type Session } from './boot.js';
import { call } from './api.js';
const perms = async (s: Session) => (((await call(s, '/api/auth/me/fe-permissions')).j?.data?.fe_permissions) || []).length;
export const test = base.extend<{ page: import('playwright/test').Page }, { s: Session }>({
  s: [async ({}, use) => { const s = await boot('/customers'); (s as any).adminPerms = await perms(s); await use(s); await s.browser.close(); }, { scope: 'worker' }],
  // Guard (15 Dec 2026): a restricted-role test that died mid-way could leave the shared sign-in SWITCHED to that user, and every later test then
  // ran as them (all of section 12 failed that way). Each test starts by checking the admin's permission count and switches back if it dropped.
  page: async ({ s }, use) => { const want = (s as any).adminPerms || 0; if (want && (await perms(s)) < want) { await call(s, '/api/exit-switch-user', {}); if ((await perms(s)) < want) throw new Error('the shared sign-in is switched to another user and could not be switched back'); }
    await use(s.page); },
});
export { expect };

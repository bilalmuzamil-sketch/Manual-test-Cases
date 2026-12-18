// zz-guard-check — THROWAWAY (never in the hand-over set: playwright.handover.config.ts ignores zz-*). 18 Dec 2026: proves fixtures/test.ts
// signInAgain. Test A drops the browser's PHPSESSID (what Staging's exit-switch-user reply did in h4-13) and shows the site now answers 401
// (positive control: the fault is really there). Test B is the next test: its page guard must sign in again and start as the full admin.
import { test, expect } from '../fixtures/test.js';
import { call } from '../fixtures/api.js';
test.describe.configure({ mode: 'serial' });
test('A · drop the session cookie', async ({ s }) => {
  await s.ctx.clearCookies({ name: 'PHPSESSID' });
  const r = await call(s, '/api/auth/me/fe-permissions'); console.log('after drop:', r.status); expect(r.status).toBe(401);
});
test('B · next test starts signed in as the admin', async ({ s, page }) => {
  const r = await call(s, '/api/auth/me/fe-permissions'); const n = (r.j?.data?.fe_permissions || []).length; console.log('B perms:', r.status, n, 'want', (s as any).adminPerms);
  expect(r.status).toBe(200); expect(n).toBe((s as any).adminPerms);
  await page.goto(`${process.env.BT_APP}/customers`); await page.waitForTimeout(6000); expect(page.url()).not.toMatch(/\/login/);
});

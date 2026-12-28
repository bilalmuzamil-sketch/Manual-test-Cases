// 153-relogin-proof.spec.ts — 28 Dec 2026: proves the "401 → sign in again in the same browser" guard (fixtures/api.ts): the session cookies are dropped on purpose, then a write and a page must still work; as a switched user the guard must stay out.
import { test, expect } from '../../../bill-to/e2e/fixtures/test.js'; import * as H from '../st.js';
test('relogin', async ({ s }) => { const drop = async () => { const keep = (await s.ctx.cookies()).filter((c) => c.name === 'sv_sso_session'); await s.ctx.clearCookies(); await s.ctx.addCookies(keep); };
  await drop(); const c = { id: await H.customer(s, 'ST-RELOGIN x' + Date.now() % 10000) as any }; if (c.id?.id) c.id = c.id.id; console.log('customer made after the lost sign-in', !!c.id); expect(c.id).toBeTruthy();
  await s.page.goto(`${H.APP}/customers/${c.id}`); await expect(s.page.locator('main')).toContainText('ST-RELOGIN', { timeout: 40000 });
  await drop(); (s as any).switched = true; const r = await H.call(s, '/api/auth/me/fe-permissions'); console.log('switched: answer', r.status); expect(r.status).toBe(401); (s as any).switched = false; });

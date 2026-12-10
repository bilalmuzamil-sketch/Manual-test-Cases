// p86_sv12289.mjs — 10 Dec 2026, Bill To Customer Portal tests: first look at sv12289.qa.shopview.com (the QA lead's cookies, /tmp only). Where am I signed in,
// which location, and what the Profile menu's "Customer Portal" opens (Slack thread from the developer: same backend/database/Bill To code as qb1).
// Pictures → p86/ (git-ignored). Read-only.
import { qaStart } from '../../credit-terms/run66/qalib.mjs';
process.env.QAFILE = '/tmp/qa-cookies/sv12289-full.json'; process.env.CK = 'sv_sso_session,PHPSESSID,cf_clearance';
const s = await qaStart('/tmp/claude-0/p86/'); const p = s.page; const o = {};
await s.go('/workorders?tab=estimate'); await p.waitForTimeout(9000); o.url = p.url(); o.head = (await p.locator('header').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300);
await p.screenshot({ path: 'p86/1-workorders.png' });
const av = p.locator('header .q-avatar, header [class*="avatar" i]').last(); await av.click().catch((e) => { o.avErr = String(e).slice(0, 100); }); await p.waitForTimeout(2000);
o.menu = (await p.locator('.q-menu:visible .q-item').allInnerTexts().catch(() => [])).map((t) => t.replace(/\s+/g, ' ').trim()); await p.screenshot({ path: 'p86/2-profile-menu.png' });
const cp = p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first();
if (await cp.count()) { const [np] = await Promise.all([p.context().waitForEvent('page', { timeout: 15000 }).catch(() => null), cp.click()]); await p.waitForTimeout(8000); const q = np || p; await q.waitForTimeout(3000); o.portalUrl = q.url(); o.portalText = (await q.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 600); await q.screenshot({ path: 'p86/3-portal.png' }); }
console.log(JSON.stringify(o, null, 1)); await s.close?.(); process.exit(0);

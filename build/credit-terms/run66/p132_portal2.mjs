// p132_portal2.mjs — 4 Dec 2026, run 66 Staging re-check: the QA site's avatar menu has "Customer Portal New" (p131) but the click opened no tab in 30 s.
// Trace what the click does (requests, popups, same-tab navigation), then follow the playbook-040 two-call entry (POST /api/token → portal /sso-login with the
// Bearer token) against whatever portal host the click names, and read the portal's invoices list.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p132/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = { req: [], pages: [] };
p.context().on('request', (r) => { const u = r.url(); if (!/\.(png|svg|woff2?|css)(\?|$)/.test(u) && !/google|sentry|intercom|segment|hotjar|launchdarkly/.test(u)) o.req.push(r.method() + ' ' + u.replace(/[0-9a-f-]{36}/g, '<id>').slice(0, 140)); });
p.context().on('response', async (r) => { if (/token|sso|portal/i.test(r.url())) o.req.push('  <= ' + r.status() + ' ' + r.url().slice(0, 120) + ' ' + (await r.text().catch(() => '')).replace(/eyJ[\w.-]+/g, '<jwt>').slice(0, 200)); });
p.context().on('page', (np) => o.pages.push('popup'));
try {
  await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o.req.length = 0;
  await p.locator('header .q-avatar, header button:has(.q-avatar)').last().click(); await p.waitForTimeout(1500);
  await p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click(); await p.waitForTimeout(15000);
  o.after = p.url(); o.toasts = (await p.locator('.q-notification').allInnerTexts().catch(() => [])).map((x) => x.replace(/\s+/g, ' ')); o.pic = await s.shot('after-click');
  for (const pg of p.context().pages()) if (pg !== p) { o.popupUrl = pg.url(); o.popupText = (await pg.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300); await pg.screenshot({ path: OUT + '09-popup.png' }).catch(() => {}); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);

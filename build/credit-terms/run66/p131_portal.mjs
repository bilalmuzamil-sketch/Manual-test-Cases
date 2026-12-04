// p131_portal.mjs — 4 Dec 2026, run 66 Staging re-check. The earlier "portal missing" read used a guessed address (/settings/portal-configuration); the proven entry
// (playbook 040) is the round avatar, top right → "Customer Portal" (a new tab on the portal host). Walk that on the QA site as Admin, record the menu, the tab's
// address and what it shows. Same pass: QuickBooks integration state (API) and one accounting-service call, as the third settled attempt.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p131/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = {}; const API = s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com');
const get = (u) => p.evaluate(async (x) => { const r = await fetch(x, { credentials: 'include', headers: { accept: 'application/json' } }); return { s: r.status, t: (await r.text()).slice(0, 200) }; }, `https://${API}${u}`);
try {
  await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  const av = p.locator('header .q-avatar, header button:has(.q-avatar)').last(); await av.click(); await p.waitForTimeout(1500);
  o.menu = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()); o.pic0 = await s.shot('avatar-menu');
  const cp = p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first(); o.hasPortal = await cp.count();
  if (o.hasPortal) { const pop = p.context().waitForEvent('page', { timeout: 30000 }).catch(() => null); await cp.click(); const np = await pop; if (np) { await np.waitForLoadState('domcontentloaded').catch(() => {}); await np.waitForTimeout(8000); o.portal = { url: np.url(), text: (await np.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300) }; await np.screenshot({ path: OUT + '02-portal.png' }); o.pic1 = OUT + '02-portal.png'; } else { o.portal = 'no new tab'; o.after = p.url(); o.pic1 = await s.shot('after-click'); } }
  else await p.keyboard.press('Escape');
  o.qb = await get('/api/bookkeeping/integration'); o.qb.connected = !o.qb.t.includes('authUrl');
  o.acct = await get('/api/accounting/customers?page=1&per_page=25&active%5B%5D=1&with_options=1');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);

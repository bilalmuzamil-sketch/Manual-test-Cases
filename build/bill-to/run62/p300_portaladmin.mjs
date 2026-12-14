// p300_portaladmin.mjs — 14 Dec 2026, PRD v33 portal tests: open the shop side of the Customer Portal from sv12289 (Profile menu → "Customer Portal")
// and list its menu links, then look for deposit pages and card-reader (terminal) settings. Read-only. Pictures → /tmp/claude-0/p300/.
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import fs from 'fs';
process.env.QAFILE = '/tmp/qa-cookies/sv12289-full.json'; process.env.CK = 'sv_sso_session,PHPSESSID,cf_clearance'; fs.mkdirSync('/tmp/claude-0/p300', { recursive: true });
const s = await qaStart('/tmp/claude-0/p300/'); const p = s.page; const o = {};
await s.go('/workorders?tab=estimate'); await p.waitForTimeout(8000);
await p.locator('header .q-avatar, header [class*="avatar" i]').last().click(); await p.waitForTimeout(2000);
const cp = p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first();
const [np] = await Promise.all([p.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), cp.click()]); const q = np || p; await q.waitForTimeout(9000);
o.url = q.url(); o.links = [...new Set(await q.locator('a[href]').evaluateAll(es => es.map(e => e.getAttribute('href') + ' | ' + e.innerText.replace(/\s+/g, ' ').trim())))].slice(0, 60);
for (const path of (process.env.PATHS || '/admin/deposits,/admin/settings,/admin/terminal,/admin/readers,/admin/settings/terminal').split(',')) { await q.goto(new URL(path, o.url).href, { waitUntil: 'domcontentloaded' }).catch(() => {}); await q.waitForTimeout(5000); o[path] = (await q.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 500); await q.screenshot({ path: `/tmp/claude-0/p300/${path.replace(/\//g, '_')}.png` }); }
console.log(JSON.stringify(o, null, 1)); process.exit(0);

// q18_hub.mjs — 7 Dec 2026: Intuit developer portal (terms accepted under Rule 145): find Sandboxes under "My Hub", list sandbox companies, open COMPANY.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q18/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {}; const CO = process.env.COMPANY || 'STAGING Canada';
const links = () => p.evaluate(() => [...document.querySelectorAll('a')].map((a) => [a.innerText.replace(/\s+/g, ' ').trim().slice(0, 50), a.href]).filter((x) => x[1] && /developer\.intuit\.com\/app|qbo/.test(x[1])).slice(0, 60));
try {
  for (const u of ['https://developer.intuit.com/app/developer/playground', 'https://developer.intuit.com/app/developer/sandboxes', 'https://developer.intuit.com/app/developer/myapps', 'https://developer.intuit.com/app/developer/homepage']) {
    await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); const t = await q.text(); o[u.split('/').pop()] = { url: p.url().slice(0, 120), hasCo: t.includes(CO), text: t.slice(0, 400) }; if (t.includes(CO)) { o.foundAt = u; break; } }
  const hub = p.getByText('My Hub', { exact: true }).first(); if (!o.foundAt && (await hub.count())) { await hub.click(); await p.waitForTimeout(3000); o.hubMenu = (await p.locator('[role=menu], [class*=menu i], [class*=dropdown i]').allInnerTexts().catch(() => [])).join(' | ').slice(0, 600); o.hubLinks = await links(); await q.shot('hub-menu'); const sb = p.getByText(/^Sandboxes?$/).first(); if (await sb.count()) { await sb.click(); await p.waitForTimeout(14000); o.sbUrl = p.url(); } }
  o.text = (await q.text()).slice(0, 1800); o.links = await links(); await q.shot('sandboxes');
  const row = p.locator('tr, [role=row], [class*="row" i], [class*="card" i], li').filter({ hasText: CO }).first(); o.row = (await row.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300);
  const go = row.locator('a, button').filter({ hasText: /go to company|open|launch/i }).first();
  if (await go.count()) { const [pop] = await Promise.all([p.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), go.click()]); const tp = pop || p; await tp.waitForLoadState('domcontentloaded').catch(() => {}); await tp.waitForTimeout(20000); o.opened = { url: tp.url().slice(0, 140), text: (await tp.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400) }; await tp.screenshot({ path: OUT + 'opened.png' }).catch(() => {});
    const ck = await p.context().cookies(); fs.writeFileSync('/tmp/intuit/qb-stgcanada-raw.json', JSON.stringify(ck)); fs.chmodSync('/tmp/intuit/qb-stgcanada-raw.json', 0o600); o.savedCookies = ck.length; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);

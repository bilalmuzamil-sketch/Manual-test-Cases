// q19_ws.mjs — 7 Dec 2026: Intuit developer portal > My Hub > Workspaces: other workspaces the QA lead belongs to and their sandbox companies (ids). Read-only.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q19/', import.meta.url).pathname; const q = await qbStart(OUT, 'stgcan'); const p = q.page; const o = {}; const net = [];
p.on('response', async (r) => { const u = r.url(); if (/developer\.intuit\.com\/.*(workspace|sandbox|compan|realm)/i.test(u) && /json/.test(r.headers()['content-type'] || '')) { try { net.push([u.slice(0, 150), (await r.text()).slice(0, 2500)]); } catch {} } });
try { await p.goto('https://developer.intuit.com/app/developer/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(10000);
  await p.getByText('My Hub', { exact: true }).first().click(); await p.waitForTimeout(2500); await p.getByText(/^Workspaces$/).first().click(); await p.waitForTimeout(14000); o.wsUrl = p.url(); o.wsText = (await q.text()).slice(0, 2000); await q.shot('workspaces');
  o.wsLinks = await p.evaluate(() => [...document.querySelectorAll('a, button, [role=option], li')].map((a) => [a.innerText.replace(/\s+/g, ' ').trim().slice(0, 60), a.href || '']).filter((x) => x[0]).slice(0, 60));
  await p.goto('https://developer.intuit.com/sandbox-companies?tab=qbo', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); o.sbText = (await q.text()).slice(0, 800);
  const sw = p.locator('[aria-label*="workspace" i], button:has-text("workspace"), [class*="workspace" i]').first(); o.sw = await sw.count(); if (o.sw) { await sw.click().catch(() => {}); await p.waitForTimeout(3000); o.swOpts = (await q.text()).slice(0, 1200); await q.shot('ws-switcher'); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
o.net = net.slice(0, 12); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 7000)); await q.close(); process.exit(0);

// q20_shared.mjs — 7 Dec 2026: Workspaces shared with the QA lead → open it → its Sandboxes (names + company ids). Read-only.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q20/', import.meta.url).pathname; const q = await qbStart(OUT, 'stgcan'); const p = q.page; const o = {};
try { await p.goto('https://developer.intuit.com/workspaces', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); const ck = p.getByRole('button', { name: 'I Understand' }); if (await ck.count()) await ck.click().catch(() => {});
  await p.getByText(/Workspaces shared with me/).first().click(); await p.waitForTimeout(6000); o.shared = (await q.text()).replace(/^.*?Workspaces shared with me \(\d+\)/, '').slice(0, 600); await q.shot('shared');
  const card = p.getByText(/ID: \d+/).last(); o.cardTxt = await card.innerText().catch(() => ''); await card.click().catch(() => {}); await p.waitForTimeout(12000); o.wsUrl = p.url(); o.wsText = (await q.text()).slice(0, 1200); await q.shot('ws-open');
  const sb = p.getByText(/^Sandbox(es| companies)?$/i).first(); if (await sb.count()) { await sb.click(); await p.waitForTimeout(12000); }
  else { await p.getByText('My Hub', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(2000); await p.getByText(/^Sandboxes$/).first().click().catch(() => {}); await p.waitForTimeout(12000); }
  o.sbUrl = p.url(); o.sbText = (await q.text()).replace(/^.*?Sandbox companies/, '').slice(0, 2500); o.sbLinks = await p.evaluate(() => [...document.querySelectorAll('a')].map((a) => [a.innerText.trim().slice(0, 40), a.href]).filter((x) => /deeplinkcompanyid/.test(x[1]))); await q.shot('ws-sandboxes');
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);

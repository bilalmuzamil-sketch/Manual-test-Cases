// q10_read.mjs — 7 Dec 2026, run 66: read the QuickBooks side for the Credit Terms tests in sandbox "CAN Staging" (QB Location's company; L0746), QA lead's Intuit session.
// TERMS=1 → Settings > All lists > Terms (all rows, active + inactive). CUST="<name>" → the customer's page (terms from Customer details) and, with OPENINV=1, its newest invoice
// (terms + due date read from the form). VEND="<name>" → vendor page + newest bill. Read-only unless an explicit write script calls it. Pictures in qb/q10-<TAG>/.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'stgcan', TAG = process.env.TAG || 'x'; const OUT = new URL(`./qb/q10-${TAG}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W, at: new Date().toISOString() };
const H = 'https://sandbox.qbo.intuit.com'; const T = async () => (await q.text());
const cookies = async () => { const b = p.getByRole('button', { name: 'I Understand' }); if (await b.count()) await b.click().catch(() => {}); };
const vals = () => p.evaluate(() => [...document.querySelectorAll('input, select')].filter((e) => e.offsetParent).map((e) => [e.getAttribute('aria-label') || e.name || e.id || e.placeholder, e.value]).filter((x) => x[1] && x[0]).slice(0, 60));
async function openEntity(kind, name) { await p.goto(`${H}/app/${kind}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); await cookies();
  const box = p.locator('input[aria-label="Search"]:not([placeholder^="Navigate"])').first(); await box.click({ force: true }).catch(() => {}); await box.fill(name); await p.waitForTimeout(6000);
  const sug = p.locator('[role=option], li, [role=listbox] *').filter({ hasText: name }).first(); if (await sug.count()) { await sug.click().catch(() => {}); } else { await p.keyboard.press('Enter'); await p.waitForTimeout(5000); const l = p.getByRole('link', { name }).first(); if (await l.count()) await l.click(); }
  await p.waitForTimeout(12000); return p.url(); }
try {
  if (process.env.TERMS) { await p.goto(`${H}/app/terms`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); await cookies();
    o.terms = await p.evaluate(() => [...document.querySelectorAll('tr, [role=row]')].map((r) => r.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.termsText = (await T()).slice(0, 1500); o.picTerms = await q.shot('terms-list');
    const inc = p.getByText(/include inactive/i).first(); if (await inc.count()) { await inc.click().catch(() => {}); await p.waitForTimeout(4000); o.termsAll = await p.evaluate(() => [...document.querySelectorAll('tr, [role=row]')].map((r) => r.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); } }
  for (const tn of (process.env.TERMOPEN || '').split('|').filter(Boolean)) { await p.goto(`${H}/app/terms`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); await cookies();
    const row = p.locator('tr, [role=row]').filter({ hasText: tn }).first(); if (!(await row.count())) { o['term:' + tn] = 'NOT IN LIST'; continue; }
    const act = row.locator('button, [role=button]').last(); await act.click().catch(() => {}); await p.waitForTimeout(1500); const ed = p.getByRole('menuitem', { name: /edit/i }).first(); if (await ed.count()) await ed.click(); else await row.locator('td').first().click().catch(() => {}); await p.waitForTimeout(5000);
    o['term:' + tn] = { vals: await vals(), radios: await p.evaluate(() => [...document.querySelectorAll('input[type=radio]')].map((r) => [(r.closest('label') || r.parentElement).innerText.replace(/\s+/g, ' ').trim().slice(0, 80), r.checked])), text: (await T()).replace(/^.*?(Name\b)/, '$1').slice(0, 600) }; o['termPic:' + tn] = await q.shot('term-' + tn.replace(/\W+/g, '-').slice(0, 30)); await p.keyboard.press('Escape'); }
  for (const [kind, name] of [['customers', process.env.CUST], ['vendors', process.env.VEND]]) { if (!name) continue; const k = kind.slice(0, 4);
    o[k + 'Url'] = await openEntity(kind, name); o[k + 'Text'] = (await T()).slice(0, 1600); o[k + 'Pic'] = await q.shot(k + '-page');
    const det = p.getByRole('tab', { name: /(Customer|Vendor) details/i }).first(); if (await det.count()) { await det.click(); await p.waitForTimeout(5000); const t = await T(); o[k + 'Terms'] = (t.match(/Terms\s+(.{1,40}?)\s+(Opening|Payment|Preferred|Tax|Billing|Notes|Account|Delivery|Business|Language|Attachments)/) || [])[1] || null; o[k + 'DetailText'] = t.replace(/^.*?details/i, '').slice(0, 1400); o[k + 'DetPic'] = await q.shot(k + '-details'); }
    if (process.env.OPENINV) { const tr = p.getByRole('tab', { name: /Transaction list|Transactions/i }).first(); if (await tr.count()) { await tr.click(); await p.waitForTimeout(6000); }
      o[k + 'Txns'] = (await p.evaluate(() => [...document.querySelectorAll('tr, [role=row]')].map((r) => r.innerText.replace(/\s+/g, ' ').trim()).filter((x) => /Invoice|Bill/.test(x)).slice(0, 10)));
      const row = p.locator('tr, [role=row]').filter({ hasText: kind === 'customers' ? /Invoice/ : /Bill/ }).first(); if (await row.count()) { await row.click().catch(() => {}); await p.waitForTimeout(15000); o[k + 'InvUrl'] = p.url().slice(0, 140); o[k + 'InvVals'] = await vals(); o[k + 'InvText'] = (await T()).slice(0, 1500); o[k + 'InvPic'] = await q.shot(k + '-invoice'); } }
  }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);

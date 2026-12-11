// s04_ah_before.mjs — 11 Dec 2026 (QA lead: capture every before-release value the Staging after-release tests need, especially calculations —
// QuickBooks, portal, invoices, AccountingHub): AccountingHub on Staging before Bill To arrives — the invoices and customers lists filtered to
// "Test-SV-12289" (number, customer, total, balance, status) and the API calls behind them. Read-only. Uses run66 stglib (QA lead's Staging session).
import { stgStart } from '../../credit-terms/run66/stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s04/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { at: new Date().toISOString(), calls: [] };
p.on('response', async (r) => { const u = r.url(); if (/accounting|ledger|ah-|accounts/i.test(u) && /json/.test(r.headers()['content-type'] || '')) o.calls.push([r.status(), u.slice(0, 160)]); });
const rows = () => p.locator('main table tbody tr, main [role=row]').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 80));
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
for (const [k, path] of [['invoices', '/accounting/sales/invoices'], ['customers', '/accounting/sales/customers']]) {
  try { await p.goto(`https://${s.HOST}${path}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000); o[k] = { url: p.url(), head: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300) };
    const box = p.locator('main input[placeholder*="earch" i]:visible').first(); o[k].search = await box.count(); if (o[k].search) { await box.fill('Test-SV-12289'); await p.keyboard.press('Enter'); await p.waitForTimeout(8000); }
    o[k].rows = await rows(); o[k].pic = await s.shot(k); } catch (e) { o[k] = { ERR: String(e).slice(0, 200) }; } save(); }
console.log(JSON.stringify({ inv: o.invoices?.rows?.length, cust: o.customers?.rows?.length, invHead: o.invoices?.head?.slice(0, 160), calls: o.calls.slice(0, 8) })); await s.close(); process.exit(0);

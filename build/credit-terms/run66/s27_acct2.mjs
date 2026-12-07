// s27_acct2.mjs — 7 Dec 2026: AccountingHub pages the Accounting tests need — Settings > Payment terms (its list), Accounting events log (what a customer save
// sends), the Accounting customer page (status control), Accounting invoice list. Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s27/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {};
const txt = async () => (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ');
try {
  await p.goto(`https://${s.HOST}/accounting/settings`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.getByText('Payment terms', { exact: true }).first().click(); await p.waitForTimeout(6000); o.ptUrl = p.url().replace(/^https:\/\/[^/]+/, ''); o.pt = (await txt()).slice(0, 1500); o.ptRows = await p.evaluate(() => [...document.querySelectorAll('main tbody tr, main .q-item')].map((r) => r.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.pic1 = await s.shot('payment-terms');
  await p.goto(`https://${s.HOST}/accounting/reports/event-log`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.ev = (await txt()).slice(0, 1500); o.evRows = await p.evaluate(() => [...document.querySelectorAll('main tbody tr')].slice(0, 15).map((r) => r.innerText.replace(/\s+/g, ' ').trim())); o.pic2 = await s.shot('event-log');
  await p.goto(`https://${s.HOST}/accounting/sales/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.cust = (await txt()).slice(0, 800); o.pic3 = await s.shot('acct-customers');
  await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.inv = (await txt()).slice(0, 800); o.pic4 = await s.shot('acct-invoices');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await s.close(); process.exit(0);

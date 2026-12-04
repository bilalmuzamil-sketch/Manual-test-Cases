// p122_cm_due2.mjs — (p121 again; New Payment clicked by its label, the invoice p121 made is reused) — 4 Dec 2026, run 66 333969 step 2: the credit memo CM-4400 (dated Oct 20, 2026, Net 30 customer "ZZ S11 969c Customer 3506") — its due date
// in the customer's unpaid-transactions list. New Payment is disabled while the customer holds only a credit, so an open invoice is added first, then
// New Payment lists the unpaid transactions with their Due column. (Stored due_date: 2026-11-19 06:00 UTC = Nov 18 23:00 in Edmonton after the clock change.)
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import { INV } from './invlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p122/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s), iv = INV(s); const o = {}; const id = '151787bb-4a9f-43fe-8b66-7bb5aed09380';
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); });
try { 
  await p.goto(`https://${s.HOST}/customers/${id}/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.rows = await p.locator('main tbody tr').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.pic1 = await s.shot('969-invoices');
  await p.locator('main').getByText('New Payment', { exact: true }).first().click({ force: true }); await p.waitForTimeout(4000); const d = p.locator('.q-dialog:visible').last(); o.dlg = (await d.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 900); o.dlgRows = await d.locator('tbody tr').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim())).catch(() => []); o.pic2 = await s.shot('969-new-payment'); await p.keyboard.press('Escape');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await s.close(); process.exit(0);

// s11p.mjs — SUPERSEDED (it called u.test() which wiped ev/296762; s11a now closes the window before Print-11) — 10 Dec 2026, Bill To run 62: 296762 step 11 only (print the new invoice). In s11a the print click timed out because "New Customer Payment"
// opens by itself after Create Invoice (seen on 296710) and covers the Finance tab; here the Finance tab is opened fresh, any window is closed, then Print.
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const a = await session(); const u = await ui(); const { p, snap, norm } = u; const pdf = PDF(u); const S = JSON.parse(fs.readFileSync('seed11.json'));
const facts = JSON.parse(fs.readFileSync('ev/296762/facts.json')); const k = S['S11-2']; u.test(296762);
await u.openJob(`/workorders/${k.id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
for (let i = 0; i < 3 && await p.locator('.q-dialog:visible').count(); i++) { await p.keyboard.press('Escape'); await p.waitForTimeout(1200); }
await snap('fin-11', [{ loc: p.locator('main').getByText(/^Invoice:/).first(), text: 'The new invoice' }], `Work order ${k.number} - Finance tab`);
const r = await pdf.print(`${u.dirOf()}Print-11`); facts['11'] = { err: r.err, head: (r.text || '').replace(/\s+/g, ' ').slice(0, 900) };
const v = await view(a, k.id); facts['11-api'] = { status: v.status, bill_to: v.bill_to_company_name, po: v.customer_po ?? v.po_number ?? null };
fs.writeFileSync('ev/296762/facts.json', JSON.stringify(facts, null, 1)); console.log(JSON.stringify(facts['11']).slice(0, 900)); process.exit(0);

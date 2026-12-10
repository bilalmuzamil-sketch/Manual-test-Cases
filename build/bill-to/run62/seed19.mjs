// seed19.mjs — 10 Dec 2026, Bill To run 62 invoice CSV tests: 296826 (S19-5: Branch, Payer COD, Solo; 5a billed to Payer, 5b self-billed, invoiced today) and
// 296827 (S19-6: the long-name customer, the symbols customer — made ON SCREEN with New Customer so the name is one the field accepts — and Payer; 6a/6b billed to Payer).
// Fort Worth. Idempotent: seed19.json.
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const FN = 'seed19.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1)); const a = await session();
const SYM = 'BT-S19-6 Symbols A&B O\'Neil <Parts> "Fleet"'; const LONG = 'BT-S19-6 Northern Plains Heavy Truck and Trailer Repair Services West';
const C = async (n) => { if (!S[n]?.id) { const r = await customer(a, n); S[n] = { id: r.id, st: r.status }; save(); } return S[n]; };
if (!S.SYM?.id) { const u = await ui(); const { p } = u; await u.s.go('/customers'); await p.waitForTimeout(2500); await p.getByRole('button', { name: /new customer/i }).first().click(); await p.waitForTimeout(2500);
  const d = p.locator('.q-dialog:visible').last(); const nm = d.locator('label').filter({ hasText: /^\s*Name/ }).first().locator('input'); await nm.fill(SYM); await p.waitForTimeout(500); S.SYM = { typed: SYM, field: await nm.inputValue() };
  await d.getByRole('button', { name: /^\s*Save/ }).last().click(); await p.waitForTimeout(4000); S.SYM.toasts = await p.locator('.q-notification:visible').allInnerTexts().catch(() => []); S.SYM.errors = await d.locator('.q-field--error').allInnerTexts().catch(() => []);
  const l = await a.call('/api/customers?search=' + encodeURIComponent('BT-S19-6 Symbols')); const hit = JSON.stringify(l.j).match(/"company_id":"([^"]+)","name":"(BT-S19-6 Symbols[^"]*(?:\\"[^"]*)*)"/) || JSON.stringify(l.j).match(/"id":"([^"]+)","name":"(BT-S19-6 Symbols[^"]*)/);
  S.SYM.list = JSON.stringify(l.j).slice(0, 400); if (hit) { S.SYM.id = hit[1]; S.SYM.saved = hit[2]; } save(); await p.keyboard.press('Escape').catch(() => {}); }
for (const n of ['BT-S19-5 Branch', 'BT-S19-5 Payer', 'BT-S19-5 Solo', LONG, 'BT-S19-6 Payer']) await C(n);
const J = async (k, cust, payer) => { if (S[k]?.done) return; const as = await asset(a, cust, k + ' Unit'); const o = { id: (await workOrder(a, cust, as.vehicle_id, as.contact_id)).id }; if (payer) o.bt = await billTo(a, o.id, payer);
  o.st = await makeComplete(a, o.id); o.inv = await invoiceWO(a, o.id); const w = await view(a, o.id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S[k] = o; save(); console.log(k, o.number, o.status, o.bill_to, JSON.stringify(o.inv).slice(0, 120)); };
await J('S19-5a', S['BT-S19-5 Branch'].id, S['BT-S19-5 Payer'].id); await J('S19-5b', S['BT-S19-5 Solo'].id); await J('S19-6a', S[LONG].id, S['BT-S19-6 Payer'].id); if (S.SYM.id) await J('S19-6b', S.SYM.id, S['BT-S19-6 Payer'].id);
console.log(JSON.stringify(S.SYM)); process.exit(0);

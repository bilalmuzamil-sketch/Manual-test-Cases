// sp16m.mjs — 15 Dec 2026, RETEST of SV-14102 ("New Invoice Ready" email to the Bill To's portal contacts only), Dipesh's fix on portal-1
// (shopview-portal-feature-branch-xn74b9.laravel.cloud, branch SV-12318-bill-to-customer-portal 6b96c21), shop site sv12289 (L0811).
//   R03 → run 62 item 296803: fresh work order for "BT-S16-3 Fleet" billed to "BT-S16-3 Payer" (both have a registered portal contact), Complete;
//         invoice created ON SCREEN (Finance tab → "Create Invoice"). Mailbox check afterwards: Payer Contact gets it, Fleet Contact does not.
//   R73 → run 62 item 587673: fresh payer "BT-S16-10 Payer R<sfx>" with NO contacts; work order for "BT-S16-3 Fleet" billed to it, Complete; invoice on
//         screen. Mailbox check: Fleet Contact gets nothing for it.
// Records: seedR1215.json (idempotent). Times of each Create Invoice → facts, for the Gmail check (done with the Gmail connector; pictures name the contact,
// never the address — mailpic.mjs). Evidence ev/<item>-r1215/. Usage: BTQAFILE=/tmp/qa-cookies/sv12289-full.json CK=sv_sso_session,PHPSESSID,cf_clearance node sp16m.mjs
import { session, customer, asset, workOrder, billTo, makeComplete, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const FN = 'seedR1215.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const P = JSON.parse(fs.readFileSync('seedP.json', 'utf8')); const sfx = S.sfx || (S.sfx = String(Date.now() % 10000)); save();
const a = await session();
const W = async (k, custId, unit, payerId) => { if (!S[k]?.id) { const as = await asset(a, custId, unit); const id = (await workOrder(a, custId, as.vehicle_id, as.contact_id)).id; S[k] = { id, bt: await billTo(a, id, payerId) }; save(); }
  if (!S[k].cp) { S[k].cp = await makeComplete(a, S[k].id); save(); } const v = await view(a, S[k].id); Object.assign(S[k], { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name }); save(); return S[k]; };
if (!S.R73payer) { const n = `BT-S16-10 Payer R${sfx}`; const r = await customer(a, n); S.R73payer = { name: n, id: r.id, st: r.status }; save(); }
await W('R03', P['BT-S16-3 Fleet'].id, `BT-S16-3 Unit R${sfx}`, P['BT-S16-3 Payer'].id);
await W('R73', P['BT-S16-3 Fleet'].id, `BT-S16-10 Unit R${sfx}`, S.R73payer.id);
console.log('seeded', JSON.stringify({ R03: [S.R03.number, S.R03.status, S.R03.bill_to], R73: [S.R73.number, S.R73.status, S.R73.bill_to] }));
const u = await ui(); const { p, snap } = u; const norm = (t) => (t || '').replace(/\s+/g, ' ').trim();
const BT = () => p.locator('label:not(.static-field__label), [data-test-id=button_bill_to_locked]').filter({ hasText: /^\s*Bill To/ }).first(); const ci = () => p.locator('button:visible', { hasText: 'Create Invoice' }).first();
for (const [k, item, payer] of [['R03', '296803', 'BT-S16-3 Payer'], ['R73', '587673', S.R73payer.name]]) { const w = S[k]; if (w.invAt) { console.log(k, 'already invoiced at', w.invAt); continue; }
  u.test(item + '-r1215'); const F = { wo: w.number };
  await u.openJob('/workorders/' + w.id); await p.waitForTimeout(2500); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
  F.billTo = norm(await BT().innerText().catch(() => '')); F.ci = await ci().count(); F.version = await p.locator('meta[name=app-version]').getAttribute('content').catch(() => null);
  await snap('finance', [{ loc: ci(), kind: F.ci ? 'good' : 'bad', text: F.ci ? 'Step 1: "Create Invoice"' : 'No "Create Invoice"' }, { loc: BT(), text: `Bill To: ${payer}` }], `Step 1: work order ${w.number} - Finance tab`);
  w.invAt = new Date().toISOString(); save(); await ci().click(); await p.waitForTimeout(8000); // never close what Create Invoice opens (L0856)
  const v = await view(a, w.id); F.status = v.status; F.invoice = v.invoice_id || null; w.invStatus = v.status; save();
  await snap('invoiced', [{ loc: p.getByText(/^\s*Invoiced\s*$/).first(), kind: v.status === 'Invoiced' ? 'good' : 'bad', text: `Step 2: the invoice is created - work order ${w.number} reads ${v.status}` }], `Step 2: after "Create Invoice" - ${w.number}`);
  F.invAt = w.invAt; fs.writeFileSync(u.dirOf() + 'facts.json', JSON.stringify(F, null, 1)); console.log(k, JSON.stringify(F)); }
await u.close?.(); process.exit(0);

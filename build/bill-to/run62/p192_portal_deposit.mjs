// p192_portal_deposit.mjs — 12 Dec 2026, Bill To test 536339 (case 10005956, PRD v32 S16-R2a): on qb1/sv12289 (shared backend), a job for "BT-S16-2 Fleet"
// (its contact "BT-S16-2 Fleet Contact" signs in to the customer portal) billed to "BT-S16-3 Payer", holding a $20.00 deposit paid by Check with Reference
// Number "CHK-1609" and Memo "ZZ deposit memo 1609" (the same call the Create Deposit window sends). Then the portal AS THE WORK'S CUSTOMER: every page that
// lists this job or its invoice — does it show the deposit, and does the reference number or memo appear anywhere? Before and after invoicing.
import { session, asset, workOrder, approve, billTo, view, invoiceWO } from './btapi.mjs'; import { portal } from './portallib.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const a = await session(); const o = { at: new Date().toISOString() }; fs.mkdirSync('p192', { recursive: true });
const F = (k, v) => { o[k] = v; fs.writeFileSync('p192/out.json', JSON.stringify(o, null, 1)); console.log(k, JSON.stringify(v).slice(0, 400)); };
const fleet = S['BT-S16-2 Fleet'].id, payer = S['BT-S16-3 Payer'].id, contactId = S['BT-S16-2 Fleet Contact'].id;
const as = await asset(a, fleet, 'S16-9 Unit'); const w = await workOrder(a, fleet, as.vehicle_id, contactId); const id = w.id; const ap = await approve(a, id); const bt = await billTo(a, id, payer);
const dp = await a.call('/api/deposits', { workOrderId: id, amount: 20, paymentMethod: process.env.PM || 'CHECK', depositDate: new Date().toISOString(), referenceNumber: 'CHK-1609', memo: 'ZZ deposit memo 1609' });
const v = await view(a, id); F('seed', { id, number: v.display_number, ap, bt, deposit: [dp.status, dp.status >= 300 ? JSON.stringify(dp.j).slice(0, 300) : ''], cust: v.company_name, bill: v.bill_to_company_name, status: v.status });
const look = async (tag) => { const P = await portal('BT-S16-2 Fleet Contact'); const p = P.page; const r = { url: p.url() };
  r.nav = (await p.locator('nav a, aside a, header a').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 20);
  r.home = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 1500); await p.screenshot({ path: `p192/${tag}-home.png` });
  const hit = p.locator('tr, a, .q-item, li').filter({ hasText: v.display_number }).first(); r.listed = await hit.count();
  if (r.listed) { await hit.click(); await p.waitForTimeout(6000); r.detailUrl = p.url(); r.detail = (await p.locator('body').innerText()).replace(/\s+/g, ' '); await p.screenshot({ path: `p192/${tag}-detail.png`, fullPage: true });
    r.hasRef = r.detail.includes('CHK-1609'); r.hasMemo = r.detail.includes('ZZ deposit memo 1609'); r.hasDeposit = /deposit/i.test(r.detail); r.has20 = /\$?20\.00/.test(r.detail); }
  F(tag, { ...r, detail: (r.detail || '').slice(0, 2500) }); await P.close?.(); };
await look('before-invoice');
const inv = await invoiceWO(a, id); const v2 = await view(a, id); F('invoice', { inv, status: v2.status, number: v2.display_number });
await look('after-invoice');
process.exit(0);

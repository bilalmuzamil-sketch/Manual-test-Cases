// s15_qb_batch1.mjs — 7 Dec 2026, run 66 on STAGING Heavy Duty (its QuickBooks = sandbox "STAGING Canada", L0746): the ShopView half of the QuickBooks tests.
// 925: term Net14 + invoice dated Oct 5 · 926: term day 10 of following month + invoices Oct 5 and Oct 28 · 931: term A synced through an invoice (deactivate later)
// · 933: term A unused + term B with an invoice · prep customers already in QuickBooks (an invoice syncs them): 929 Net 30, 930 own Net 20 (+ a ready WO), 075 Net 30
// (+ a ready WO), 106 Net 30. Every invoice kept with Charge Account. Names carry T so nothing existed in QuickBooks before.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const OUT = new URL('./s15/', import.meta.url).pathname; const s = await stgStart(OUT); const c = CT(s); const iv = SINV(s); const T = process.env.T || String(Date.now() % 10000).padStart(4, '0'); const o = { where: s.where.name, T, started: new Date().toISOString() };
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const step = async (k, f) => { const r = {}; try { await f(r); } catch (e) { r.ERR = String(e).slice(0, 300); r.errPic = await s.shot(k + '-error').catch(() => ''); } o[k] = r; save(); };
const term = async (name, kind, n) => { const r = await c.create(name, kind, n); return r; };
const inv = async (name, termName, date, tag, opts = {}) => { const w = await iv.readyWO(name, termName, 0, opts); const i = await iv.invoice(w.woId, date, s.shot, tag); return { wo: w, due: (i.payWin || '').match(/[A-Z][a-z]{2} \d{1,2}, \d{4} ([A-Z][a-z]{2} \d{1,2}, \d{4})/)?.[1] || null, payWin: i.payWin, kept: i.chargeAccount, num: (i.after.match(/Invoice:?\s*(INV-[A-Z0-9-]+)/) || [])[1], invDate: (i.after.match(/Invoice date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4})/) || [])[1], dueOnInv: (i.after.match(/Due date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4})/) || [])[1], pics: [i.picBefore, i.picPay, i.picAfter] }; };
await step('925', async (r) => { r.A = `ZZ CT925 Net14 ${T}`; r.mk = await term(r.A, 'net', 14); r.inv = await inv(`ZZ CT925 Customer ${T}`, r.A, '10/05/2026', '925'); });
await step('926', async (r) => { r.A = `ZZ CT926 Day10 ${T}`; r.mk = await term(r.A, 'day', 10); r.inv1 = await inv(`ZZ CT926 Customer ${T}`, r.A, '10/05/2026', '926a'); r.inv2 = await inv(null, r.A, '10/28/2026', '926b', { existing: r.inv1.wo.customerId }); });
await step('931', async (r) => { r.A = `ZZ CT931 Net14 ${T}`; r.mk = await term(r.A, 'net', 14); r.inv = await inv(`ZZ CT931 Customer ${T}`, r.A, '', '931'); });
await step('933', async (r) => { r.A = `ZZ CT933 A Net14 ${T}`; r.B = `ZZ CT933 B Net20 ${T}`; r.mkA = await term(r.A, 'net', 14); r.mkB = await term(r.B, 'net', 20); r.inv = await inv(`ZZ CT933 Customer ${T}`, r.B, '', '933'); });
await step('929', async (r) => { r.cust = `CT-S8-05 Customer ${T}`; r.inv = await inv(r.cust, 'Net 30', '', '929prep'); });
await step('930', async (r) => { r.term = `CT-S8-06 Net 20 ${T}`; r.mk = await term(r.term, 'net', 20); r.cust = `CT-S8-06 Customer ${T}`; r.inv = await inv(r.cust, r.term, '', '930prep'); r.wo2 = await iv.readyWO(null, r.term, 0, { existing: r.inv.wo.customerId }); });
await step('075', async (r) => { r.cust = `CT-V10-04 Customer ${T}`; r.inv = await inv(r.cust, 'Net 30', '', '075prep'); r.wo2 = await iv.readyWO(null, 'Net 30', 0, { existing: r.inv.wo.customerId }); });
await step('106', async (r) => { r.cust = `CT-V10-05 Customer ${T}`; r.inv = await inv(r.cust, 'Net 30', '', '106prep'); });
await s.page.waitForTimeout(60000); o.ue = await iv.unexported(T); o.done = new Date().toISOString(); save(); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);

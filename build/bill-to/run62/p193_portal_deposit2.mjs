// p193_portal_deposit2.mjs — 12 Dec 2026, test 536339 continued (job from p192): make the job Complete and invoice it, then in the customer portal AS
// "BT-S16-2 Fleet Contact" visit every menu page (Approvals, Invoices, Payments) and the job's invoice detail; search each for the deposit, "CHK-1609" and
// "ZZ deposit memo 1609". Positive control: the same pages as the payer's contact? (BT-S16-3 Payer Contact) — shows whether the portal shows the deposit at all.
import { session, view, invoiceWO, makeComplete, completeLines } from './btapi.mjs'; import { portal, BASE } from './portallib.mjs'; import fs from 'fs';
const a = await session(); const P192 = JSON.parse(fs.readFileSync('p192/out.json')); const id = P192.seed.id, num = P192.seed.number; const o = { at: new Date().toISOString() };
const F = (k, v) => { o[k] = v; fs.writeFileSync('p193/out.json', JSON.stringify(o, null, 1)); console.log(k, JSON.stringify(v).slice(0, 500)); }; fs.mkdirSync('p193', { recursive: true });
let v = await view(a, id); if (v.status !== 'Invoiced') { F('complete', [await completeLines?.(a, id).catch((e) => String(e)), await makeComplete(a, id).catch((e) => String(e))]); F('invoice', await invoiceWO(a, id)); v = await view(a, id); }
F('job', { status: v.status, number: v.display_number, bill: v.bill_to_company_name, total: v.invoice_total || v.total, balance: v.invoice_balance });
for (const who of ['BT-S16-2 Fleet Contact', 'BT-S16-3 Payer Contact']) { const P = await portal(who); const p = P.page; const r = {}; const tag = who.split(' ')[1].toLowerCase();
  for (const path of ['/approvals', '/invoices', '/payments']) { await p.goto(BASE + path, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const t = (await p.locator('main, body').first().innerText()).replace(/\s+/g, ' ');
    r[path] = { has: t.includes(num), ref: t.includes('CHK-1609'), memo: t.includes('ZZ deposit memo 1609'), dep: /deposit/i.test(t), snippet: t.slice(Math.max(0, t.indexOf(num) - 100), t.indexOf(num) + 400) }; await p.screenshot({ path: `p193/${tag}${path.replace('/', '-')}.png` }); }
  await p.goto(BASE + '/invoices', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const row = p.locator('tr').filter({ hasText: num }).first();
  if (await row.count()) { await row.click(); await p.waitForTimeout(7000); const t = (await p.locator('body').innerText()).replace(/\s+/g, ' '); r.detail = { url: p.url(), ref: t.includes('CHK-1609'), memo: t.includes('ZZ deposit memo 1609'), dep: /deposit/i.test(t), text: t.slice(0, 3000) }; await p.screenshot({ path: `p193/${tag}-invoice-detail.png`, fullPage: true }); }
  F(who, r); await P.close(); }
process.exit(0);

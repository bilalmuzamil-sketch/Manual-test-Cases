// s16.mjs — 10 Dec 2026, Bill To run 62 section 16 (QuickBooks sync), the QA lead's nine priority tests, ON SCREEN at Fort Worth Fleet Center (qb1) and in
// the QuickBooks sandbox company "QA 1 CA" (qbread.mjs, the QA lead's Intuit session from /tmp — never printed). Records come from seed16.json (seed16.mjs).
// One numbering per test: ShopView pictures (Screenshot-N-*.png) and QuickBooks pictures (QB-N-*.png, git-ignored, TMS only) share ev/<item>/marks.json.
// facts → ev/<item>/facts16.json. Usage: ONLY=296808,296811 node s16.mjs
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { qb, CUST_INPUT } from '../qbread.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const S = JSON.parse(fs.readFileSync('seed16.json')); const a = await session();
const u = await ui(); const { p, snap, norm } = u; const dlg = () => p.locator('.q-dialog:visible'); const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
fs.mkdirSync('ev/qbtmp', { recursive: true }); const Q = await qb('ev/qbtmp'); const st = await Q.start(); console.log('QuickBooks company', st.cid, st.url.slice(0, 60));
let facts = {}, item = null; const F = (k, v) => { facts[k] = v; fs.writeFileSync(`ev/${item}/facts16.json`, JSON.stringify(facts, null, 1)); console.log(item, k, JSON.stringify(v).slice(0, 400)); };
const begin = (i) => { item = i; facts = {}; u.test(i); Q.setNumbering(u); };
// ---- ShopView steps ----
const fin = async (k, title) => { await u.openJob(`/workorders/${S[k].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
  const ci = p.locator('button:visible', { hasText: 'Create Invoice' }); const n = await ci.count(); await snap('finance', [{ loc: ci, kind: n ? 'good' : 'bad', text: n ? '"Create Invoice"' : 'no "Create Invoice"' }], title); return n; };
const createInvoice = async (k, title) => { const rounds = [];
  for (let i = 0; i < 8; i++) { const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first();
    if (await dlg().count()) { const btn = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Pick All|Complete All Lines|Mark Reviewed|Pick|Confirm|Yes|OK|Save)\s*$/i }).first(); const t = (await btn.innerText().catch(() => '')).trim();
      rounds.push('dlg:' + (t || norm(await dlg().last().innerText().catch(() => '')).slice(0, 60))); if (t) await btn.click().catch(() => {}); else await p.keyboard.press('Escape'); await p.waitForTimeout(3500); continue; }
    if ((await ci.count()) && (await ci.isEnabled())) { rounds.push('createInvoice'); await ci.click(); await p.waitForTimeout(7000); for (let j = 0; j < 3 && await dlg().count(); j++) { rounds.push('closed:' + norm(await dlg().last().innerText().catch(() => '')).slice(0, 50)); await p.keyboard.press('Escape'); await p.waitForTimeout(1000); } break; }
    const mr = p.locator('button:visible:enabled', { hasText: /Mark Reviewed/i }).first(); if (await mr.count()) { rounds.push('markReviewed'); await mr.click(); await p.waitForTimeout(3500); continue; }
    rounds.push('stuck'); break; }
  const v = await view(a, S[k].id); const r = { rounds, status: v.status, number: v.display_number, total: v.total_cost, balance: v.invoice_balance, invoice_id: v.invoice_id, bill_to: v.bill_to_company_name };
  await p.reload(); await p.waitForTimeout(4000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click().catch(() => {}); await p.waitForTimeout(4000);
  await snap('invoiced', [{ loc: p.locator('main').getByText(/Invoice\s*#|Invoiced|Total/i), kind: r.invoice_id ? 'good' : 'bad', text: r.invoice_id ? `invoice ${r.number}, total $${Number(r.total).toFixed(2)}` : 'no invoice' }], title); return r; };
const uxApi = async () => ((await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []);
const waitUx = async (num, want = true, secs = 120) => { for (let t = 0; t < secs; t += 10) { const L = await uxApi(); const x = L.filter((y) => y.number === num || (y.errorMessage || '').includes(num)); if (!!x.length === want) return x.map((y) => ({ type: y.type, number: y.number, customer: y.customer, reason: y.errorMessage })); await sleep(10000); } return 'timeout'; };
// the report on screen: Reports → "QB Unexported" (route /reports/unexported-items, Customers tab). rows: [{ match, want (regex on the row text), label, absent }]
const unexported = async (title, rows) => { await u.s.go('/reports/unexported-items'); await p.waitForTimeout(7000); const out = []; const m = [];
  for (const r of rows) { const tr = p.locator('main tr').filter({ hasText: r.match }); const n = await tr.count(); const txt = n ? norm(await tr.first().innerText()) : ''; const ok = r.absent ? n === 0 : n > 0 && (!r.want || r.want.test(txt));
    out.push({ match: String(r.match), rows: n, text: txt, ok }); m.push({ loc: n ? tr.first() : p.locator('main table').first(), kind: ok ? 'good' : 'bad', text: r.label + (ok ? '' : ' — NOT as expected') }); }
  await snap('unexported', m, title); return out; };
const custEdit = async (k, newName) => { await u.custPage(S[k].id); await p.waitForTimeout(1500); const r = {};
  await snap('customer', [{ loc: p.locator('main').getByText(S[k].name, { exact: false }), text: `customer page of "${S[k].name}"` }], `The customer page of "${S[k].name}"`);
  await p.locator('main .q-card').first().locator('button, i').filter({ hasText: /^edit$/ }).first().click().catch(() => {}); await p.waitForTimeout(2500); r.dialog = norm(await dlg().last().innerText().catch(() => '')).slice(0, 120);
  await snap('edit-open', [{ loc: dlg().last(), text: 'Edit Customer window' }], 'The Edit Customer window opens');
  const nm = dlg().last().locator('input').first(); await nm.fill(newName); r.typed = await nm.inputValue(); await snap('renamed', [{ loc: nm, text: `"${r.typed}"` }], `The name field reads "${newName}"`);
  await dlg().last().locator('button').filter({ hasText: /^\s*Save\s*$/i }).first().click(); await p.waitForTimeout(4000); r.closed = (await dlg().count()) === 0;
  const hit = p.locator('main').getByText(newName, { exact: false }); r.shown = await hit.count(); await snap('saved', [{ loc: hit, kind: r.shown ? 'good' : 'bad', text: `page shows "${newName}"` }], `Saved: the customer page shows "${newName}"`); return r; };
// ---- the tests ----
const T = {
  async 296808() { const k = 'BT-S17-3'; F('s1', await fin(k, 'Work order BT-S17-3 (S12289-20260), Finance tab: "Create Invoice"'));
    const inv = await createInvoice(k, 'Invoice created in ShopView, billed to "BT-S17-3 Twin Fleet"'); F('s2', inv);
    F('s3api', await waitUx(inv.number, true, 150));
    F('s3', await unexported('QB Unexported report: the invoice waits with the "already linked" reason', [{ match: inv.number, want: /QuickBooks customer BT-S17-3 Twin Fleet is already linked to another ShopView customer\./, label: 'reason: "QuickBooks customer BT-S17-3 Twin Fleet is already linked to another ShopView customer."' }]));
    const q = await Q.invoice(inv.number, true, { searchTitle: `QuickBooks: search for ${inv.number}`, searchMarks: [] }); F('s4', { found: q.found, list: q.searchText });
    const c = await Q.customer('BT-S17-3 Twin Fleet', { detailTitle: 'QuickBooks customer "BT-S17-3 Twin Fleet", Transaction List' }); F('s5', { id: c.id, url: c.url, has: (c.detailText || '').includes(inv.number), text: (c.detailText || '').slice(0, 1500) }); },
  async 296811() { const k = 'BT-S17-6'; F('s1', await fin(k, 'Work order BT-S17-6 (S12289-20268), Finance tab: "Create Invoice"'));
    const inv = await createInvoice(k, 'Invoice created; its total is noted'); F('s2', inv); F('sent', await waitUx(inv.number, false, 120)); await sleep(20000);
    const q = await Q.invoice(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-S17-6 Solo' }, { text: /^\$[\d,]+\.\d\d$/, label: 'total' }] }); F('s3', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, url: q.url }); },
};
for (const i of ONLY) { try { begin(i); await T[i](); } catch (e) { F('error', String(e.stack || e).slice(0, 600)); } }
await u.close?.(); await Q.close?.(); process.exit(0);

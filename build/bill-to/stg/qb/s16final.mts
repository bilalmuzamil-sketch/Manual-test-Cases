// s16final.mts — 19 Dec 2026 FINAL PASS copy of s16stg.mts (names BT-F19-…, seed_final.json, pictures /tmp/claude-0/finalqb, facts ev-final/; sed-made, logic unchanged).
// s16stg.mts — 17 Dec 2026, Bill To run 62 section 16 (QuickBooks sync), the ten QuickBooks tests ON STAGING at "Staging Heavy Duty - 9919" and in the
// QuickBooks sandbox company "STAGING Canada". Staging port of run62/s16.mjs (QA site, 10 Dec), records from seed_final.json (seed_stg.mjs).
// Sign-in: the e2e suite's own Staging route (e2e/fixtures/boot.ts, quick-login with BT_SSO — ONE admin session; every API read below goes through
// the SAME browser session, so nothing signs in twice). QuickBooks: qbread.mjs with the QA lead's saved Intuit session (qb-stg-1217, never printed).
// v26.50 traps built in: never close the payment window Create Invoice opens (Escape CANCELS the invoice — L0789; reload instead), the window can take
// > 6 s (L0896), Staging location names all start with "Staging" (L0897), the first QuickBooks send of a NEW customer fails once (L0805, SV-14103).
// Pictures: /tmp/claude-0/finalqb/ev/<item>/Screenshot-N-*.png (ShopView, 2x) and QB-N-*.png (QuickBooks, 1x; they show the QA lead's account — NEVER
// committed). Facts: /tmp/claude-0/finalqb/ev/<item>/facts.json (full) + build/bill-to/stg/qb/ev/<item>.json (no page text, committed).
// Run (from build/bill-to/e2e): BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Heavy Duty" BT_SSO=… BT_DPR=2 BT_VW=1440 BT_VH=900 \
//   ONLY=296811,296806 npx tsx ../stg/qb/s16stg.mts
import { boot } from '../../e2e/fixtures/boot.js';
import { call } from '../../e2e/fixtures/api.js';
import { openJob, norm, woBillTo } from '../../e2e/fixtures/ui.js';
// @ts-ignore — plain ESM helper
import { qb, CUST_INPUT } from '../../qbread.mjs';
import fs from 'fs';

const HERE = new URL('.', import.meta.url).pathname; const S: any = JSON.parse(fs.readFileSync(HERE + 'seed_final.json', 'utf8'));
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const DPR = Number(process.env.BT_DPR || 2);
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms)); const log = (...x: any[]) => console.log(new Date().toISOString().slice(11, 19), ...x);
const s = await boot('/customers'); const p = s.page; const version = await p.evaluate(() => (document.querySelector('meta[name=app-version]') as any)?.content || null);
log('signed in, build', version);
const api = (path: string, body?: unknown) => call(s, path, body);
const view = async (id: string) => { const v = (await api('/api/work-orders/view/' + id)).j?.data; return v?.work_order || v || {}; };
const dlg = () => p.locator('.q-dialog:visible');

// ---- evidence ----
let item = '', dir = '', n = 0, marks: any[] = [], facts: any = {}, t0 = '';
const PUB = HERE + 'ev-final/'; fs.mkdirSync(PUB, { recursive: true });
const pubFacts = () => { const strip = (v: any): any => { if (Array.isArray(v)) return v.map(strip); if (v && typeof v === 'object') { const o: any = {}; for (const [k, x] of Object.entries(v)) if (!/text|detail|url|shot|list$/i.test(k) || typeof x !== 'string') o[k] = strip(x); return o; } return v; };
  fs.writeFileSync(PUB + item + '.json', JSON.stringify({ item, build: version, start: t0, facts: strip(facts) }, null, 1)); };
const F = (k: string, v: any) => { facts[k] = v; fs.writeFileSync(dir + 'facts.json', JSON.stringify({ item, build: version, start: t0, facts }, null, 1)); pubFacts(); log(item, k, JSON.stringify(v).slice(0, 400)); };
const begin = (i: string) => { if (/^\d+b$/.test(i)) { item = i.slice(0, -1); dir = `/tmp/claude-0/finalqb/ev/${item}/`; marks = JSON.parse(fs.readFileSync(dir + 'marks.json', 'utf8')); n = marks.reduce((a: number, x: any) => Math.max(a, x.n), 0);
    const old = JSON.parse(fs.readFileSync(dir + 'facts.json', 'utf8')); facts = { ...old.facts, resumedAt: new Date().toISOString() }; t0 = old.start; Q.setNumbering(U); return; } // "<item>b": carry on a stopped test (same folder, numbering, facts)
  item = i; dir = `/tmp/claude-0/finalqb/ev/${i}/`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); n = 0; marks = []; facts = {}; t0 = new Date().toISOString(); Q.setNumbering(U); };
const saveMarks = () => fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1));
const U = { dirOf: () => dir, next: () => ++n, push: (m: any) => { marks.push(m); saveMarks(); } };
async function box(loc: any) { try { const b = await loc.first().boundingBox({ timeout: 3000 }); return b ? [b.x * DPR, b.y * DPR, b.width * DPR, b.height * DPR].map(Math.round) : null; } catch { return null; } }
type M = { loc?: any; box?: number[]; kind?: string; text: string };
async function snap(tag: string, m: M[] = [], title = '') { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(400); const mk: any[] = [];
  for (const x of m) { const b = x.box || (x.loc ? await box(x.loc) : null); mk.push(b ? { b, kind: x.kind || 'good', text: x.text } : { b: null, kind: x.kind || 'good', text: x.text, missing: true }); }
  await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk, scale: DPR }); saveMarks(); return n; }

// ---- QuickBooks ----
const Q: any = await qb('/tmp/claude-0/finalqb/qbtmp', 'STAGING Canada', process.env.QBWHICH || 'stg-1217'); const st = await Q.start(); log('QuickBooks', st.cid, st.url.replace(/\?.*/, ''));
if (st.cid !== '9341456794918254' || /accounts\.intuit|sign-in/i.test(st.url)) { console.log('QUICKBOOKS NOT SIGNED IN / NOT STAGING Canada — stop'); process.exit(3); }
const qInv = async (num: string, want: boolean, o: any = {}) => { let q: any; for (let i = 0; i < 5; i++) { q = await Q.invoice(num, want, o); if (q.found === want) break; await sleep(30000); } return q; };

// ---- ShopView steps ----
const finance = async () => { const t = p.getByRole('tab', { name: /^\s*Finance/ }).first(); await t.click().catch(async () => p.locator('.q-tab', { hasText: 'Finance' }).first().click()); await p.waitForTimeout(5000); };
async function fin(id: string, title: string, ps = false) { await openJob(p, id, ps); await finance(); const ci = p.locator('button:visible', { hasText: 'Create Invoice' }); const c = await ci.count();
  await snap(ps ? 'ps-finance' : 'finance', [{ loc: ci, kind: c ? 'good' : 'bad', text: c ? '"Create Invoice"' : 'no "Create Invoice"' }], title); return c; }
// Create Invoice: clear the windows that come BEFORE it (pick / complete lines / mark reviewed); after the click NEVER close the payment window
// (it cancels the invoice) — wait for the invoice to exist, then reload and go back to the Finance tab.
async function createInvoice(id: string, title: string, ps = false) { const rounds: string[] = [];
  for (let i = 0; i < 8; i++) { const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first();
    if (await dlg().count()) { const btn = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Pick All|Complete All Lines|Mark Reviewed|Pick|Confirm|Yes|OK|Save)\s*$/i }).first(); const t = (await btn.innerText().catch(() => '')).trim();
      rounds.push('dlg:' + (t || norm(await dlg().last().innerText().catch(() => '')).slice(0, 60))); if (t) await btn.click().catch(() => {}); else await p.keyboard.press('Escape'); await p.waitForTimeout(3500); continue; }
    if ((await ci.count()) && (await ci.isEnabled())) { rounds.push('createInvoice'); await ci.click(); let v: any = {};
      for (let k = 0; k < 30; k++) { await p.waitForTimeout(1000); v = await view(id); if (v.invoice_id) break;
        if (await dlg().count()) { const txt = norm(await dlg().last().innerText().catch(() => '')); if (!/Payment/i.test(txt)) { const b = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Create Invoice)\s*$/i }).last(); if (await b.count()) { rounds.push('confirm:' + txt.slice(0, 50)); await b.click().catch(() => {}); } } } }
      if (await dlg().count()) rounds.push('window left open: ' + norm(await dlg().last().innerText().catch(() => '')).slice(0, 60)); await p.waitForTimeout(2500); break; }
    const mr = p.locator('button:visible:enabled', { hasText: /Mark Reviewed/i }).first(); if (await mr.count()) { rounds.push('markReviewed'); await mr.click(); await p.waitForTimeout(3500); continue; }
    rounds.push('stuck'); break; }
  const v = await view(id); const r = { rounds, status: v.status, number: v.display_number, total: v.total_cost, balance: v.invoice_balance, invoice_id: v.invoice_id, bill_to: v.bill_to_company_name };
  await p.reload(); await p.waitForTimeout(4500); await finance();
  await snap(ps ? 'ps-invoiced' : 'invoiced', [{ loc: p.locator('main').getByText(/Invoice\s*#|INV-|Invoiced/i), kind: r.invoice_id ? 'good' : 'bad', text: r.invoice_id ? `invoice ${r.number}${r.total ? `, total $${Number(r.total).toFixed(2)}` : ''}` : 'no invoice' }], title);
  if (r.invoice_id) await totalShot(`Invoice ${r.number}: its total on the invoice`); return r; }
// the invoice's total, scrolled into view on the Finance tab's invoice (a claim about a total needs it on screen)
async function totalShot(title: string) { const t = p.locator('main').getByText(/^\s*Total\s*$/).last(); await t.scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(800);
  const up = (e: any) => { let x = e; for (let i = 0; i < 4 && x.parentElement; i++) { x = x.parentElement; if (/\$\s*[\d,]+\.\d\d/.test(x.innerText || '')) break; } return x; };
  const info = await t.evaluate((e: any, f: string) => { const x = (new Function('return ' + f)())(e); const r = x.getBoundingClientRect(); return { b: [r.x, r.y, r.width, r.height], txt: x.innerText }; }, up.toString()).catch(() => null);
  const txt = info ? norm(info.txt) : '';
  await snap('total', [{ box: info ? info.b.map((v: number) => Math.round(v * DPR)) : undefined, text: txt ? `"${txt}"` : 'Total', kind: txt ? 'good' : 'bad' }], title); return txt; }
const uxApi = async () => ((await api('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []);
const uxOf = async (num: string) => (await uxApi()).filter((y: any) => y.number === num || (y.errorMessage || '').includes(num)).map((y: any) => ({ type: y.type, number: y.number, customer: y.customer, reason: y.errorMessage }));
const waitUx = async (num: string, want = true, secs = 150) => { for (let t = 0; t < secs; t += 10) { const x = (await uxOf(num)).filter((y) => want || y.number === num); if (!!x.length === want) return x; await sleep(10000); } return 'timeout: ' + JSON.stringify(await uxOf(num)); };
const IR = (x: string) => new RegExp(`Invoice Create\\s*${x}`); const PR = (x: string) => new RegExp(`Payment Create\\s*\\S*.*${x}`);
const RQ = (P: string) => new RegExp(`QuickBooks customer ${P} is already linked to another ShopView customer\\.`);
type Row = { match: any; want?: RegExp; label: string; absent?: boolean };
async function unexported(title: string, rows: Row[]) { await p.goto(`${process.env.BT_APP}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); const out: any[] = []; const m: M[] = [];
  // 17 Dec (Staging, 1440 px): the reason column sits to the right of a wide Customer column, OUT OF VIEW — scroll the table sideways to the first
  // listed row's reason cell before the picture, and box the reason cell itself (the whole row's box would point at text nobody can see)
  const REASON = /already linked|Waiting for invoice|was marked as exported|error|QuickBooks/i; let scrolled = false;
  for (const r of rows) { const tr = p.locator('main tr').filter({ hasText: r.match }); const c = await tr.count(); const txt = c ? norm(await tr.first().innerText()) : ''; const ok = r.absent ? c === 0 : c > 0 && (!r.want || r.want.test(txt));
    const cell = c ? tr.first().locator('td').filter({ hasText: REASON }).first() : null; const hasCell = cell ? (await cell.count()) > 0 : false;
    if (hasCell && !scrolled) { await cell!.evaluate((e: any) => e.scrollIntoView({ block: 'center', inline: 'center' })).catch(() => {}); await p.waitForTimeout(800); scrolled = true; }
    out.push({ match: String(r.match), rows: c, text: txt, ok, cell: hasCell ? cell : null, label: r.label }); m.push({ loc: hasCell ? cell : c ? tr.first() : p.locator('main table').first(), kind: ok ? 'good' : 'bad', text: r.label + (ok ? '' : ' — NOT as expected') }); }
  await snap('unexported', m, title);
  // 17 Dec (Staging): the Error cell cuts a long reason with "…" — hover each listed reason and picture the full sentence
  for (const o of out) { if (!o.cell) continue; await o.cell.hover().catch(() => {}); await p.waitForTimeout(1800); const tip = p.locator('.q-tooltip:visible, [role=tooltip]:visible').last(); const tc = await tip.count();
    o.hover = tc ? norm(await tip.innerText().catch(() => '')) : ''; o.title = await o.cell.evaluate((e: any) => e.getAttribute('title') || e.querySelector('[title]')?.getAttribute('title') || '').catch(() => '');
    await snap('ux-hover', [{ loc: tc ? tip : o.cell, kind: o.ok ? 'good' : 'bad', text: o.hover ? 'full reason on hover' : 'no tooltip' }], `${o.label} — the full reason, shown on hover`); await p.mouse.move(5, 5); await p.waitForTimeout(500); }
  for (const o of out) { delete o.cell; delete o.label; } return out; }
async function uxButton(match: any, label: string, title: string) { await p.goto(`${process.env.BT_APP}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); const tr = p.locator('main tr').filter({ hasText: match }).first();
  const b = tr.locator('button').filter({ hasText: new RegExp('^\\s*' + label + '\\s*$', 'i') }).first(); const c = await b.count(); const rowText = norm(await tr.innerText().catch(() => ''));
  await b.scrollIntoViewIfNeeded().catch(() => {}); await snap('ux-' + label.replace(/\W+/g, '-').toLowerCase(), [{ loc: b, kind: c ? 'good' : 'bad', text: `"${label}"` }], title); if (!c) return { clicked: false, row: rowText };
  await b.click(); await p.waitForTimeout(3000); let conf: string | null = null;
  if (await dlg().count()) { conf = norm(await dlg().last().innerText()).slice(0, 300); await snap('ux-confirm', [{ loc: dlg().last(), text: 'Confirm window' }], 'The confirm window'); await dlg().last().locator('button').filter({ hasText: /^\s*(Yes|Confirm|OK|Mark As Exported|Export|Continue)\s*$/i }).last().click().catch(() => {}); await p.waitForTimeout(4000); }
  return { clicked: true, row: rowText, confirm: conf, toasts: (await p.locator('.q-notification').allInnerTexts().catch(() => [])).map(norm) }; }
const custPage = async (id: string) => { await p.goto(`${process.env.BT_APP}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); };
async function custEdit(k: string, newName: string) { const c = S[k]; await custPage(c.id); const r: any = {};
  await snap('customer', [{ loc: p.locator('main').getByText(c.name, { exact: false }), text: `customer page of "${c.name}"` }], `The customer page of "${c.name}"`);
  await p.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(3000); r.dialog = norm(await dlg().last().innerText().catch(() => '')).slice(0, 80);
  await snap('edit-open', [{ loc: dlg().last(), text: 'Edit Customer window' }], 'The Edit Customer window opens');
  const nm = dlg().last().locator('input').first(); await nm.fill(newName); r.typed = await nm.inputValue(); await snap('renamed', [{ loc: nm, text: `"${r.typed}"` }], `The name field reads "${newName}"`);
  for (let i = 0; i < 2 && (await dlg().count()); i++) { await dlg().last().getByRole('button', { name: /^\s*save\s*$/i }).last().click().catch(() => {}); await p.waitForTimeout(4000); } r.closed = (await dlg().count()) === 0;
  await p.reload(); await p.waitForTimeout(4000); const hit = p.locator('main').getByText(newName, { exact: false }); r.shown = await hit.count();
  await snap('saved', [{ loc: hit, kind: r.shown ? 'good' : 'bad', text: `page shows "${newName}"` }], `Saved: the customer page shows "${newName}"`); return r; }
const tab = async (id: string, t: string) => { await custPage(id); await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(5000); };
const row = (num: string) => p.locator('main tbody tr:visible').filter({ hasText: num }).first();
const tickRow = async (num: string) => { const r = row(num); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1200); };
async function payWindow(title: string) { const d = dlg().last(); const txt = norm(await d.innerText()).slice(0, 900); await snap('pay-window', [{ loc: d, text: title }], title);
  await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Cash\s*$/i }).first().click().catch(async () => p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click()); await p.waitForTimeout(800);
  await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await p.waitForTimeout(6000);
  return { window: txt, toasts: (await p.locator('.q-notification').allInnerTexts().catch(() => [])).map(norm), open: await dlg().count() }; }
// payer of a job: its Invoices tab → tick the invoice → New Payment → Cash → Make Payment
async function payFromTab(custKey: string, num: string, amt: string, woId: string) { await tab(S[custKey].id, 'Invoices'); await tickRow(num);
  await snap('payer-invoices', [{ loc: row(num), text: `${num} ticked, ${amt}` }], `"${S[custKey].name}" - Invoices tab, ${num} ticked`);
  await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3500); const pay = await payWindow(`New Customer Payment - ${amt} from ${S[custKey].name}`);
  const v = await view(woId); await p.reload(); await p.waitForTimeout(4500); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click().catch(() => {}); await p.waitForTimeout(4500);
  await snap('paid', [{ loc: row(num), kind: Number(v.invoice_balance) === 0 ? 'good' : 'bad', text: `${num}: balance $${Number(v.invoice_balance).toFixed(2)}` }], `Payment recorded: ${num} balance $${Number(v.invoice_balance).toFixed(2)}`); return { ...pay, balance: v.invoice_balance }; }
const qbRec = (id: string, title: string) => Q.customerById(id, { title });
async function paidPic(label: string, nums: string[], texts: string[], key?: string) { const c = S[key || label]; await tab(c.id, 'Invoices'); const tg = p.locator('.q-toggle').filter({ hasText: /Open only/ }).first();
  const on = await tg.getAttribute('aria-checked').catch(() => null); if (on !== 'false') { await tg.click().catch(() => {}); await p.waitForTimeout(4000); }
  const rows: any = {}; for (const x of nums) rows[x] = norm(await row(x).innerText().catch(() => ''));
  F('invoicesOpenOnlyOff', { toggle: await tg.getAttribute('aria-checked').catch(() => null), rows });
  await snap('paid-invoices', nums.map((x, i) => ({ loc: row(x), kind: /\$0\.00/.test(rows[x]) ? 'good' : 'bad', text: texts[i] })), `"${c.name}" - Invoices tab with "Open only" switched off: the paid invoice${nums.length > 1 ? 's' : ''}`);
  await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Payments/ }).first().click().catch(() => {}); await p.waitForTimeout(4500);
  const prow = p.locator('main tbody tr:visible').first(); F('payments', (await p.locator('main tbody tr:visible').allInnerTexts()).map(norm).slice(0, 5));
  await snap('payments', [{ loc: prow, text: 'the payment' }], `"${c.name}" - Payments tab: the payment`); }
const has = (t: string, x: string) => (t || '').includes(x);

const T: Record<string, () => Promise<void>> = {
  // "<item>t": the invoice total pictures for a test run before totalShot existed (17 Dec: 296811, 296806) — the same invoices, read again on screen
  // "<item>u": the Unexported report picture again with the reason column in view (17 Dec: the first pictures of 296808/296812 showed the rows, the reason was off to the right)
  async '296808u'() { const n = S['BT-F19-3'].number; F('s3', await unexported(`QB Unexported report: ${n} waits with the "already linked" reason (reason column in view)`, [{ match: IR(n), want: RQ('BT-F19-3 Twin Fleet'), label: 'reason: "QuickBooks customer BT-F19-3 Twin Fleet is already linked to another ShopView customer."' }])); },
  async '296812u'() { const n1 = S['BT-F19-8-1'].number, n2 = S['BT-F19-8-2'].number; F('s6', await unexported(`QB Unexported report: only ${n1} waits (reason column in view)`, [{ match: IR(n1), want: RQ('BT-F19-8 Twin Fleet'), label: `${n1}: "already linked" reason` }, { match: IR(n2), absent: true, label: `${n2} not listed` }, { match: PR(n2), absent: true, label: 'its payment not listed' }])); },
  // 296815 was stopped on 17 Dec 05:35 right after step 3 (to add the hover pictures); steps 4-12 carried on from the same state (invoice + payment waiting)
  async '296815b'() { const inv = facts.s2; await sleep(5000);
    F('s4', await unexported('QB Unexported report: the invoice and its $100.00 payment both wait', [{ match: IR(inv.number), want: RQ('BT-F19-9 Twin Fleet'), label: 'invoice: "already linked" reason' }, { match: PR(inv.number), want: new RegExp(`Waiting for invoice ${inv.number} to be sent to QuickBooks\\. It is sent once that invoice is\\.`), label: `payment: "Waiting for invoice ${inv.number} to be sent…"` }]));
    const oid = S['BT-F19-9 Owner'].qb.id; const c = await qbRec(oid, `QuickBooks customer "BT-F19-9 Twin Fleet" (record ${oid}), Transaction List: neither the invoice nor a $100.00 payment`); F('s5', { id: oid, named: has(c.text, 'BT-F19-9 Twin Fleet'), has: has(c.text, inv.number), payment: /Payment/.test(c.text) });
    F('s6_9', await custEdit('BT-F19-9 Twin', 'BT-F19-9 Payer Unique'));
    F('s10', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export on ${inv.number}`)); await sleep(60000); F('s10api', await uxOf(inv.number));
    F('s11', await unexported('QB Unexported report again: neither the invoice nor its payment is listed', [{ match: IR(inv.number), absent: true, label: `${inv.number} not listed` }, { match: PR(inv.number), absent: true, label: 'its payment not listed' }]));
    if ((facts.s11 || []).some((x: any) => !x.ok)) { F('s10b', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export pressed a second time on ${inv.number}`)); await sleep(60000); F('s10bapi', await uxOf(inv.number));
      F('s11b', await unexported('QB Unexported report after the second Export', [{ match: IR(inv.number), absent: true, label: `${inv.number} not listed` }, { match: PR(inv.number), absent: true, label: 'its payment not listed' }])); }
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /PAID|Paid|Balance due/i, label: 'paid' }] }); F('s12', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, paid: /PAID|Paid/.test(q.detailText || '') });
    const c2 = await qbRec(oid, `QuickBooks customer "BT-F19-9 Twin Fleet" (record ${oid}) still has neither`); F('s12b', { has: has(c2.text, inv.number), named: has(c2.text, 'BT-F19-9 Twin Fleet') });
    const pu = await Q.customer('BT-F19-9 Payer Unique', { detailTitle: 'QuickBooks customer "BT-F19-9 Payer Unique": the invoice and the $100.00 payment' }); F('s12c', { id: pu.id, has: has(pu.detailText, inv.number), payment: /Payment/.test(pu.detailText || '') }); },
  async '296814u'() { const n = S['BT-F19-7'].number, L = 'BT-F19-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest'; F('s3', await unexported(`QB Unexported report: ${n}'s reason with the long name, inside its own cell`, [{ match: IR(n), want: RQ(L), label: 'reason with the long name, inside its own cell' }])); },
  // 296814 steps 3-4 as a tester sees them: the report as it opens (table scrolled fully left), then the table scrolled sideways to its right edge (p109_ux_scroll.mjs route)
  async '296814v'() { const n = S['BT-F19-7'].number; await p.goto(`${process.env.BT_APP}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); const tr = p.locator('main tr').filter({ hasText: IR(n) }).first();
    const sc = await p.evaluate(() => { const t = document.querySelector('main table'); let e: any = t; while (e && e !== document.body) { const s = getComputedStyle(e); if ((s.overflowX === 'auto' || s.overflowX === 'scroll') && e.scrollWidth > e.clientWidth) { e.setAttribute('data-zz-scroll', '1'); return { sw: e.scrollWidth, cw: e.clientWidth, left: e.scrollLeft }; } e = e.parentElement; } return null; });
    const heads = async () => (await p.locator('main th').evaluateAll((es) => es.map((h: any) => { const r = h.getBoundingClientRect(); return [h.innerText.trim(), Math.round(r.left), Math.round(r.right)]; })));
    await tr.evaluate((e: any) => e.scrollIntoView({ block: 'center', inline: 'nearest' })).catch(() => {}); await p.evaluate(() => { const e: any = document.querySelector('[data-zz-scroll]'); if (e) e.scrollLeft = 0; }); await p.waitForTimeout(1000);
    F('before', { box: sc, heads: await heads() }); await snap('before-scroll', [{ loc: tr.locator('td').nth(3), text: `${n}: the long name in the Customer column; the Error, Export Manually and Mark As Exported columns start beyond the right edge` }], `Step 3: the report as it opens at 1440 px — ${n}'s row, before scrolling the table sideways`);
    await p.evaluate(() => { const e: any = document.querySelector('[data-zz-scroll]'); if (e) e.scrollLeft = e.scrollWidth; }); await p.waitForTimeout(1500);
    const bx = tr.locator('button').filter({ hasText: /^\s*Export\s*$/i }).first(), bm = tr.locator('button').filter({ hasText: /^\s*Mark As Exported\s*$/i }).first(); F('after', { heads: await heads(), export: await bx.boundingBox(), mark: await bm.boundingBox() });
    await snap('after-scroll', [{ loc: bx, text: '"Export" in full' }, { loc: bm, text: '"Mark As Exported" in full' }], `Step 4: after scrolling the table sideways to its right edge — every column, ${n}'s buttons in full`); },
  // "<item>p": the paid invoices as a tester checks them — the payer's Invoices tab hides paid invoices while "Open only" is on (17 Dec, Staging), so
  // switch "Open only" off and picture the rows (Balance $0.00 / Paid), plus the Payments tab
  async '296812p'() { await paidPic('BT-F19-8 Twin', [S['BT-F19-8-2'].number], ['S2-44426: Balance $0.00, paid']); },
  async '296815p'() { await paidPic('BT-F19-9 Payer Unique', [S['BT-F19-9'].number], [`${S['BT-F19-9'].number}: Balance $0.00, paid`], 'BT-F19-9 Twin'); },
  async '296817p'() { await paidPic('BT-F19-11 Twin', [S['BT-F19-11'].number], [`${S['BT-F19-11'].number}: Balance $0.00, paid`]); },
  async '296816q'() { const n2 = S['BT-F19-10-2'].number; const q = await qInv(n2, true, { detailTitle: `QuickBooks invoice ${n2}: still $80.00 due there`, detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-10 Twin Fleet' }, { text: /Balance due/i, label: 'balance due $80.00' }] }); F('s7inv', { found: q.found, customer: q.customer, total: q.total, listAmount: q.listAmount, due80: /BALANCE DUE\s*\$80\.00|Balance due\s*\$?80\.00/i.test(q.detailText || '') }); },
  async '296816p'() { await paidPic('BT-F19-10 Twin', [S['BT-F19-10-1'].number, S['BT-F19-10-2'].number], ['Balance $0.00', 'Balance $0.00']); },
  async '296811t'() { const W = S['BT-F19-6']; await openJob(p, W.id); await finance(); F('total', { number: W.number, total: await totalShot(`Work order BT-F19-6 (${W.number}), Finance tab: the invoice total`) }); },
  async '296806t'() { const W = S['BT-F19-1'], P = S['BT-F19-1 PS']; await openJob(p, W.id); await finance(); F('totalWO', { number: W.number, total: await totalShot(`Work order BT-F19-1 (${W.number}), Finance tab: the invoice total`) });
    await openJob(p, P.id, true); await finance(); F('totalPS', { number: P.number, total: await totalShot(`Part sale BT-F19-1 (${P.number}), Finance tab: the invoice total`) }); },
  async 296811() { const k = 'BT-F19-6', W = S[k]; F('s1', await fin(W.id, `Work order BT-F19-6 (${W.number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(W.id, 'Invoice created, BT-F19-6 Solo bills itself; total noted'); F('s2', inv); F('s2ux', await waitUx(inv.number, false, 150));
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-6 Solo' }, { text: /Balance due|Total/i, label: 'total' }] }); F('s3', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, url: q.url });
    const r = await qbRec(S['BT-F19-6 Solo'].qb.id, `QuickBooks customer "BT-F19-6 Solo" (record ${S['BT-F19-6 Solo'].qb.id}): ${inv.number}`); F('s3rec', { has: has(r.text, inv.number) }); },
  async 296806() { const pid = S['BT-F19-1 Payer'].qb.id; const pre = await qbRec(pid, `Before the test: the QuickBooks customer record of "BT-F19-1 Payer" (id ${pid})`); F('pre', { id: pid, named: has(pre.text, 'BT-F19-1 Payer') });
    F('s1_4', await custEdit('BT-F19-1 Payer', 'BT-F19-1 Payer Renamed')); const W = S['BT-F19-1']; F('s5', await fin(W.id, `Work order BT-F19-1 (${W.number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(W.id, 'Invoice created; its total is noted'); F('s6', inv); F('s6ux', await waitUx(inv.number, false, 150));
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /Balance due|Total/i, label: 'total' }] }); F('s7', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total });
    const P = S['BT-F19-1 PS']; F('s8', await fin(P.id, `Part sale BT-F19-1 (${P.number}), Finance tab: "Create Invoice"`, true)); const ps = await createInvoice(P.id, 'Part sale invoice created', true); F('s9', ps); F('s9ux', await waitUx(ps.number, false, 150));
    const q2 = await qInv(ps.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }] }); F('s10', { found: q2.found, listCustomer: q2.listCustomer, listAmount: q2.listAmount, customer: q2.customer, total: q2.total });
    const rec = await qbRec(pid, `The same QuickBooks record (id ${pid}) holds both invoices`); F('s7_10rec', { hasWO: has(rec.text, inv.number), hasPS: has(rec.text, ps.number), renamed: has(rec.text, 'BT-F19-1 Payer Renamed') });
    const fl = await Q.customer('BT-F19-1 Fleet', { listTitle: 'QuickBooks customers matching "BT-F19-1 Fleet"' }); F('fleet', { mentions: fl.mentions, hasWO: has(fl.detailText, inv.number), hasPS: has(fl.detailText, ps.number) });
    const c = await Q.customer('BT-F19-1 Payer', { listTitle: 'QuickBooks customers matching "BT-F19-1 Payer": only one record' }); F('s11', { mentions: c.mentions, id: c.id, list: (c.detailText || '').match(/\d+\s*[-–]\s*\d+ of \d+/)?.[0] }); },
  async 296807() { const qid = S.qbfix['BT-F19-2 Payer'].id; const pre = await Q.customer('BT-F19-2 Payer', { listTitle: 'Before the test: QuickBooks has one customer "BT-F19-2 Payer"' }); F('pre', { mentions: pre.mentions, id: pre.id, made: qid });
    const W1 = S['BT-F19-2-1'], W2 = S['BT-F19-2-2']; F('s1', await fin(W1.id, `Work order BT-F19-2-1 (${W1.number}), Finance tab: "Create Invoice"`)); const i1 = await createInvoice(W1.id, 'Invoice created, billed to "BT-F19-2 Payer"'); F('s2', i1); F('s2ux', await waitUx(i1.number, false, 150));
    const q1 = await qInv(i1.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-2 Payer' }] }); F('s3', { found: q1.found, listCustomer: q1.listCustomer, customer: q1.customer, total: q1.total });
    const r1 = await qbRec(pre.id || qid, `QuickBooks record ${pre.id || qid} ("BT-F19-2 Payer") holds ${i1.number}`); F('s3rec', { id: pre.id || qid, has: has(r1.text, i1.number) });
    F('s4_7', await custEdit('BT-F19-2 Payer', 'BT-F19-2 Payer Renamed')); F('s8', await fin(W2.id, `Work order BT-F19-2-2 (${W2.number}), Finance tab: "Create Invoice"`));
    const i2 = await createInvoice(W2.id, 'Second invoice created (the payer bills itself)'); F('s9', i2); F('s9ux', await waitUx(i2.number, false, 150));
    const q2 = await qInv(i2.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }] }); F('s10', { found: q2.found, listCustomer: q2.listCustomer, customer: q2.customer, total: q2.total });
    const r2 = await qbRec(pre.id || qid, `The same QuickBooks record ${pre.id || qid} holds both invoices`); F('s10rec', { has1: has(r2.text, i1.number), has2: has(r2.text, i2.number) });
    const c = await Q.customer('BT-F19-2 Payer', { listTitle: 'QuickBooks customers matching "BT-F19-2 Payer": no new customer' }); F('s10b', { mentions: c.mentions, id: c.id, list: (c.detailText || '').match(/\d+\s*[-–]\s*\d+ of \d+/)?.[0] });
    F('s11', await unexported('QB Unexported report: neither invoice is listed', [{ match: i1.number, absent: true, label: `${i1.number} not listed` }, { match: i2.number, absent: true, label: `${i2.number} not listed` }])); F('s11api', await uxOf(i1.number).then(async (a) => a.concat(await uxOf(i2.number)))); },
  async 296808() { const W = S['BT-F19-3']; F('s1', await fin(W.id, `Work order BT-F19-3 (${W.number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(W.id, 'Invoice created in ShopView, billed to "BT-F19-3 Twin Fleet"'); F('s2', inv); F('s3api', await waitUx(inv.number, true, 180));
    F('s3', await unexported('QB Unexported report: the invoice waits with the "already linked" reason', [{ match: IR(inv.number), want: RQ('BT-F19-3 Twin Fleet'), label: 'reason: "QuickBooks customer BT-F19-3 Twin Fleet is already linked to another ShopView customer."; customer BT-F19-3 Twin Fleet' }]));
    const q = await Q.invoice(inv.number, true, { searchTitle: `QuickBooks: search for ${inv.number} - no invoice`, searchMarks: [{ text: /No results|no matches/i, label: 'No results' }] }); F('s4', { found: q.found, list: q.searchText });
    const c = await qbRec(S['BT-F19-3 Owner'].qb.id, `QuickBooks customer "BT-F19-3 Twin Fleet" (record ${S['BT-F19-3 Owner'].qb.id}), Transaction List: no ${inv.number}`); F('s5', { id: S['BT-F19-3 Owner'].qb.id, named: has(c.text, 'BT-F19-3 Twin Fleet'), has: has(c.text, inv.number), link: has(c.text, S['BT-F19-3 Owner link-wo'].number) }); },
  async 296809() { const W = S['BT-F19-4']; const num = W.number;
    const pre = await qInv(num, true, { detailTitle: `Before the test: QuickBooks has invoice ${num} on "BT-F19-4 Payer"`, detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-4 Payer' }] }); F('pre', { found: pre.found, listCustomer: pre.listCustomer, customer: pre.customer, listAmount: pre.listAmount });
    await openJob(p, W.id); await finance();
    await snap('finance', [{ loc: p.locator('main').getByText(/INV-|Invoice/).first(), text: `invoice ${num}` }], `Work order BT-F19-4 (${num}), Finance tab: the invoice`); F('s1', { status: (await view(W.id)).status });
    const kb = p.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false; for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await p.waitForTimeout(1200); const it = p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await p.keyboard.press('Escape'); }
    await p.waitForTimeout(2500); await snap('reverse-confirm', [{ loc: dlg().last(), text: 'Reverse' }], 'Reverse the invoice'); await dlg().last().locator('button').filter({ hasText: /^\s*(Reverse|Yes|Confirm)\s*$/i }).last().click().catch(() => {}); await p.waitForTimeout(7000);
    const v2 = await view(W.id); F('s2', { menu: found, status: v2.status, invoice: v2.invoice_id }); await p.reload(); await p.waitForTimeout(5000); await snap('reversed', [{ loc: p.locator('body').getByText(/^\s*Complete\s*$/).first(), text: 'Complete' }], 'Work order BT-F19-4 is back to Complete');
    await sleep(30000); const q = await qInv(num, false, { searchTitle: `QuickBooks: search for ${num} - the invoice was deleted`, searchMarks: [{ text: /No results|no matches/i, label: 'No results' }] }); F('s3', { found: q.found, list: q.searchText });
    const rec = await qbRec(S['BT-F19-4 Payer'].qb.id, `QuickBooks customer "BT-F19-4 Payer": no invoice ${num}`); F('s3rec', { has: has(rec.text, num) });
    await openJob(p, W.id); await p.waitForTimeout(1500); const BT = woBillTo(p); if (!(await BT.isVisible().catch(() => false))) { await p.locator('i').filter({ hasText: /^expand_more$/ }).first().click().catch(() => {}); await p.waitForTimeout(1500); }
    F('s4', { text: norm(await BT.innerText()), locked: (await p.locator('[data-test-id=button_bill_to_locked]').count()) > 0 }); await snap('billto', [{ loc: BT, text: 'Bill To - BT-F19-4 Payer, not locked' }], 'Customer card: "Bill To" reads BT-F19-4 Payer');
    await BT.click(); await p.waitForTimeout(2000); F('s5', await p.locator('.q-menu:visible .q-item').count()); await snap('list', [{ loc: p.locator('.q-menu:visible').first(), text: 'The list opens' }], 'The Bill To list opens');
    await BT.locator('input').fill('BT-F19-4 New Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-F19-4 New Payer' }).first().click(); await p.waitForTimeout(3500);
    F('s6', norm(await BT.innerText())); await snap('picked', [{ loc: BT, text: 'Bill To - BT-F19-4 New Payer' }], '"Bill To" reads BT-F19-4 New Payer');
    F('s7', await fin(W.id, 'Finance tab: "Create Invoice"')); const inv = await createInvoice(W.id, 'Invoice created again'); F('s8', { ...inv, same: inv.number === num }); F('s8ux', await waitUx(inv.number, false, 150));
    const q2 = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-4 New Payer' }] }); F('s9', { found: q2.found, listCustomer: q2.listCustomer, customer: q2.customer, total: q2.total });
    const r2 = await qbRec(S['BT-F19-4 New Payer'].qb.id, `QuickBooks customer "BT-F19-4 New Payer": invoice ${inv.number}`); F('s9rec', { has: has(r2.text, inv.number) }); },
  async 296814() { const W = S['BT-F19-7'], L = 'BT-F19-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest'; F('vw', await p.evaluate(() => [innerWidth, devicePixelRatio]));
    F('s1', await fin(W.id, `Work order BT-F19-7 (${W.number}), Finance tab: "Create Invoice"`)); const inv = await createInvoice(W.id, `Invoice created in ShopView, billed to "${L}"`); F('s2', inv); F('s3api', await waitUx(inv.number, true, 180));
    F('s3', await unexported('QB Unexported report: the long name stays inside its cell', [{ match: IR(inv.number), want: RQ(L), label: 'reason with the long name, inside its own cell' }]));
    const tr = p.locator('main tr').filter({ hasText: inv.number }).first();
    F('s3cells', await tr.evaluate((t: any) => { const W = innerWidth; const cells = [...t.querySelectorAll('td')]; return { W, tableRight: Math.round(t.closest('table').getBoundingClientRect().right),
      heads: [...t.closest('table').querySelectorAll('th')].map((h: any) => { const r = h.getBoundingClientRect(); return [h.innerText.trim(), Math.round(r.left), Math.round(r.right)]; }),
      cells: cells.map((c: any, i: number) => { const r = c.getBoundingClientRect(); const kids = [...c.querySelectorAll('*')].map((e: any) => e.getBoundingClientRect()); const maxR = Math.max(r.right, ...kids.map((x: any) => x.right)); const maxB = Math.max(r.bottom, ...kids.map((x: any) => x.bottom));
        const nx = cells[i + 1]?.getBoundingClientRect(); return { t: c.innerText.trim().slice(0, 90), l: Math.round(r.left), r: Math.round(r.right), top: Math.round(r.top), b: Math.round(r.bottom), spillsRight: maxR > r.right + 1, spillsDown: maxB > r.bottom + 1, overlapsNext: nx ? maxR > nx.left + 1 : false }; }) }; }));
    const sc = await p.evaluate(() => { const t = document.querySelector('main table'); let e: any = t; while (e && e !== document.body) { const s = getComputedStyle(e); if ((s.overflowX === 'auto' || s.overflowX === 'scroll') && e.scrollWidth > e.clientWidth) { e.setAttribute('data-zz-scroll', '1'); return { sw: e.scrollWidth, cw: e.clientWidth }; } e = e.parentElement; } return null; });
    F('s4box', sc); await tr.scrollIntoViewIfNeeded().catch(() => {}); await p.evaluate(() => { const e: any = document.querySelector('[data-zz-scroll]'); if (e) e.scrollLeft = e.scrollWidth; }); await p.waitForTimeout(1500);
    const bx = tr.locator('button').filter({ hasText: /^\s*Export\s*$/i }).first(), bm = tr.locator('button').filter({ hasText: /^\s*Mark As Exported\s*$/i }).first(); const inView = async (l: any) => { const b = await l.boundingBox().catch(() => null); return b ? b.x >= 0 && b.x + b.width <= 1440 : false; };
    F('s4', { export: await inView(bx), mark: await inView(bm), heads: (await p.locator('main th:visible').allInnerTexts()).map(norm) });
    await snap('after-scroll', [{ loc: bx, text: '"Export" in full' }, { loc: bm, text: '"Mark As Exported" in full' }], `Step 4: the report after scrolling the table to its right edge — ${inv.number}'s buttons in full`); },
  async 296815() { const W = S['BT-F19-9']; F('s1', await fin(W.id, `Work order BT-F19-9 (${W.number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(W.id, 'Invoice created in ShopView ($100.00, billed to "BT-F19-9 Twin Fleet")'); F('s2', inv);
    F('s3', await payFromTab('BT-F19-9 Twin', inv.number, '$100.00', W.id)); F('s4api', await waitUx(inv.number, true, 150)); await sleep(30000);
    F('s4', await unexported('QB Unexported report: the invoice and its $100.00 payment both wait', [{ match: IR(inv.number), want: RQ('BT-F19-9 Twin Fleet'), label: 'invoice: "already linked" reason' }, { match: PR(inv.number), want: new RegExp(`Waiting for invoice ${inv.number} to be sent to QuickBooks\\. It is sent once that invoice is\\.`), label: `payment: "Waiting for invoice ${inv.number} to be sent…"` }]));
    const oid = S['BT-F19-9 Owner'].qb.id; const c = await qbRec(oid, `QuickBooks customer "BT-F19-9 Twin Fleet" (record ${oid}), Transaction List: neither the invoice nor a $100.00 payment`); F('s5', { id: oid, named: has(c.text, 'BT-F19-9 Twin Fleet'), has: has(c.text, inv.number), payment: /Payment/.test(c.text) });
    F('s6_9', await custEdit('BT-F19-9 Twin', 'BT-F19-9 Payer Unique'));
    F('s10', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export on ${inv.number}`)); await sleep(60000); F('s10api', await uxOf(inv.number));
    F('s11', await unexported('QB Unexported report again: neither the invoice nor its payment is listed', [{ match: IR(inv.number), absent: true, label: `${inv.number} not listed` }, { match: PR(inv.number), absent: true, label: 'its payment not listed' }]));
    if ((facts.s11 || []).some((x: any) => !x.ok)) { // the known first-send failure (L0805, SV-14103): Export pressed a second time, then steps 11-12 read again
      F('s10b', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export pressed a second time on ${inv.number}`)); await sleep(60000); F('s10bapi', await uxOf(inv.number));
      F('s11b', await unexported('QB Unexported report after the second Export', [{ match: IR(inv.number), absent: true, label: `${inv.number} not listed` }, { match: PR(inv.number), absent: true, label: 'its payment not listed' }])); }
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /PAID|Paid|Balance due/i, label: 'paid' }] }); F('s12', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, paid: /PAID|Paid/.test(q.detailText || '') });
    const c2 = await qbRec(oid, `QuickBooks customer "BT-F19-9 Twin Fleet" (record ${oid}) still has neither`); F('s12b', { has: has(c2.text, inv.number), named: has(c2.text, 'BT-F19-9 Twin Fleet') });
    const pu = await Q.customer('BT-F19-9 Payer Unique', { detailTitle: 'QuickBooks customer "BT-F19-9 Payer Unique": the invoice and the $100.00 payment' }); F('s12c', { id: pu.id, has: has(pu.detailText, inv.number), payment: /Payment/.test(pu.detailText || '') }); },
  async 296812() { const W1 = S['BT-F19-8-1'], W2 = S['BT-F19-8-2'];
    F('s1', await fin(W1.id, `Work order BT-F19-8-1 (${W1.number}), Finance tab: "Create Invoice"`)); const i1 = await createInvoice(W1.id, 'Invoice created, billed to "BT-F19-8 Twin Fleet"'); F('s2', i1);
    F('s3', await fin(W2.id, `Work order BT-F19-8-2 (${W2.number}), Finance tab: "Create Invoice"`)); const i2 = await createInvoice(W2.id, 'Invoice created ($80.00, BT-F19-8 Twin Fleet bills itself)'); F('s4', i2);
    F('s5', await payFromTab('BT-F19-8 Twin', i2.number, '$80.00', W2.id));
    await sleep(90000); F('s6api', (await uxApi()).filter((y: any) => /BT-F19-8/.test(JSON.stringify(y))).map((y: any) => ({ type: y.type, number: y.number, reason: y.errorMessage })));
    F('s6', await unexported('QB Unexported report: only BT-F19-8-1\'s invoice waits', [{ match: IR(i1.number), want: RQ('BT-F19-8 Twin Fleet'), label: `${i1.number}: "already linked" reason` }, { match: IR(i2.number), absent: true, label: `${i2.number} not listed` }, { match: PR(i2.number), absent: true, label: 'its payment not listed' }]));
    const q1 = await Q.invoice(i1.number, true, { searchTitle: `QuickBooks: search for ${i1.number} - no invoice`, searchMarks: [{ text: /No results|no matches/i, label: 'No results' }] }); F('s7', { found: q1.found });
    const q2 = await qInv(i2.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-F19-8 Twin Fleet' }, { text: /PAID|Paid|Balance due/i, label: 'paid' }] }); F('s8', { found: q2.found, listCustomer: q2.listCustomer, listAmount: q2.listAmount, customer: q2.customer, total: q2.total });
    const oid = S['BT-F19-8 Owner'].qb.id; const r = await qbRec(oid, `QuickBooks "BT-F19-8 Twin Fleet" (record ${oid}, the one linked to BT-F19-8 Owner): its transactions`); F('s9', { id: oid, named: has(r.text, 'BT-F19-8 Twin Fleet'), has2: has(r.text, i2.number), has1: has(r.text, i1.number), payment: /Payment/.test(r.text), amt80: /\$80\.00/.test(r.text) }); },
  async 296816() { const n1 = S['BT-F19-10-1'].number, n2 = S['BT-F19-10-2'].number; await tab(S['BT-F19-10 Twin'].id, 'Invoices');
    F('s1', await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e: any) => e.innerText.replace(/\s+/g, ' ').trim()))); await snap('tab', [{ loc: row(n1), text: `${n1} - Customer BT-F19-10 Fleet` }, { loc: row(n2), text: n2 }], '"BT-F19-10 Twin Fleet" - Invoices tab');
    await tickRow(n1); await snap('tick1', [{ loc: row(n1), text: 'ticked' }], `${n1} ticked`); await tickRow(n2); await snap('tick2', [{ loc: row(n2), text: 'ticked' }], `${n2} ticked`);
    await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3500); const pay = await payWindow('New Customer Payment - both invoices, $180.00'); F('s4_5', pay);
    await p.reload(); await p.waitForTimeout(5000); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click().catch(() => {}); await p.waitForTimeout(4500);
    F('s5', { b1: (await view(S['BT-F19-10-1'].id)).invoice_balance, b2: (await view(S['BT-F19-10-2'].id)).invoice_balance }); await snap('after', [{ loc: row(n1), text: 'Balance $0.00' }, { loc: row(n2), text: 'Balance $0.00' }], 'Both invoices Balance $0.00');
    await sleep(75000); F('s6', await unexported('QB Unexported report: the $180.00 payment waits as a whole', [{ match: PR(n1), want: new RegExp(`Waiting for invoice ${n1} to be sent to QuickBooks\\. It is sent once that invoice is\\.`), label: `$180.00 payment: "Waiting for invoice ${n1}…"` }, { match: IR(n1), want: RQ('BT-F19-10 Twin Fleet'), label: `${n1}: "already linked" reason` }]));
    F('s6api', (await uxApi()).filter((x: any) => /BT-F19-10/.test(x.customer || '')).map((x: any) => ({ type: x.type, number: x.number, reason: x.errorMessage })));
    const oid = S['BT-F19-10 Owner'].qb.id; const c = await qbRec(oid, `QuickBooks customer "BT-F19-10 Twin Fleet" (record ${oid}): ${n2} $80.00 still unpaid, no $180.00 payment`); F('s7', { id: oid, named: has(c.text, 'BT-F19-10 Twin Fleet'), has2: has(c.text, n2), has1: has(c.text, n1), payment: /Payment/.test(c.text), d180: /180\.00/.test(c.text) }); },
  async 296817() { const num = S['BT-F19-11'].number;
    F('s1', await unexported('QB Unexported report: the invoice and its $100.00 payment', [{ match: IR(num), want: RQ('BT-F19-11 Twin Fleet'), label: `${num}: "already linked" reason` }, { match: PR(num), want: new RegExp(`Waiting for invoice ${num} to be sent to QuickBooks\\. It is sent once that invoice is\\.`), label: 'payment: "Waiting for invoice…"' }]));
    F('s2', await uxButton(IR(num), 'Mark As Exported', `Mark As Exported on ${num}`)); await sleep(15000);
    F('s3', await unexported('QB Unexported report reloaded: the invoice is gone, the payment has the new reason', [{ match: IR(num), absent: true, label: `${num} no longer listed` }, { match: PR(num), want: new RegExp(`Invoice ${num} was marked as exported, so this payment is not sent automatically\\. Export it or mark it as exported\\.`), label: `payment: "Invoice ${num} was marked as exported, so this payment is not sent automatically. Export it or mark it as exported."` }]));
    F('s3api', (await uxApi()).filter((x: any) => /BT-F19-11/.test(x.customer || '')).map((x: any) => ({ type: x.type, number: x.number, reason: x.errorMessage })));
    const oid = S['BT-F19-11 Owner'].qb.id; const c = await qbRec(oid, `QuickBooks customer "BT-F19-11 Twin Fleet" (record ${oid}): neither ${num} nor the $100.00 payment`); F('s4', { id: oid, named: has(c.text, 'BT-F19-11 Twin Fleet'), has: has(c.text, num), payment: /Payment/.test(c.text) }); },
};
for (const i of ONLY) { begin(i); try { await T[i](); F('end', new Date().toISOString()); } catch (e: any) { F('error', String(e.stack || e).slice(0, 700)); await snap('error', [], 'error').catch(() => {}); } }
await Q.close?.(); await s.browser.close(); process.exit(0);

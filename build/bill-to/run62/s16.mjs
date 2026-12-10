// s16.mjs — 10 Dec 2026, Bill To run 62 section 16 (QuickBooks sync), the QA lead's nine priority tests, ON SCREEN at Fort Worth Fleet Center (qb1) and in
// the QuickBooks sandbox company "QA 1 CA" (qbread.mjs, the QA lead's Intuit session from /tmp — never printed). Records come from seed16.json (seed16.mjs).
// One numbering per test: ShopView pictures (Screenshot-N-*.png) and QuickBooks pictures (QB-N-*.png, git-ignored, TMS only) share ev/<item>/marks.json.
// facts → ev/<item>/facts16.json. Usage: ONLY=296808,296811 node s16.mjs
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { qb, CUST_INPUT } from '../qbread.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const S = JSON.parse(fs.readFileSync('seed16.json')); const a = await session();
const u = await ui(); const { p, snap, norm } = u; const dlg = () => p.locator('.q-dialog:visible'); const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
fs.mkdirSync('ev/qbtmp', { recursive: true }); const Q = await qb('ev/qbtmp'); const st = await Q.start(); console.log('QuickBooks company', st.cid, st.url.slice(0, 60));
let facts = {}, item = null; const F = (k, v) => { facts[k] = v; fs.writeFileSync(`ev/${item}/facts16.json`, JSON.stringify(facts, null, 1)); console.log(item, k, JSON.stringify(v).slice(0, 400)); };
// "<item>b" = carry on <item> after a stop: same folder, numbering and facts16.json (btui resume)
const begin = (i) => { if (/b$/.test(i)) { item = i.slice(0, -1); try { facts = JSON.parse(fs.readFileSync(`ev/${item}/facts16.json`, 'utf8')); } catch { facts = {}; } u.resume(item); } else { item = i; facts = {}; u.test(i); } Q.setNumbering(u); };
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
  await p.locator('main .q-card').first().locator('button, i').filter({ hasText: /^(edit_note|edit)$/ }).first().click().catch(() => {}); /* the card's icon is edit_note (s10a) */ await p.waitForTimeout(2500); r.dialog = norm(await dlg().last().innerText().catch(() => '')).slice(0, 120);
  await snap('edit-open', [{ loc: dlg().last(), text: 'Edit Customer window' }], 'The Edit Customer window opens');
  const nm = dlg().last().locator('input').first(); await nm.fill(newName); r.typed = await nm.inputValue(); await snap('renamed', [{ loc: nm, text: `"${r.typed}"` }], `The name field reads "${newName}"`);
  await dlg().last().locator('button').filter({ hasText: /^\s*Save\s*$/i }).first().click(); await p.waitForTimeout(4000); r.closed = (await dlg().count()) === 0;
  const hit = p.locator('main').getByText(newName, { exact: false }); r.shown = await hit.count(); await snap('saved', [{ loc: hit, kind: r.shown ? 'good' : 'bad', text: `page shows "${newName}"` }], `Saved: the customer page shows "${newName}"`); return r; };
// ---- the tests ----
const tab = async (k, t) => { await u.custPage(S[k].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(4500); };
const row = (num) => p.locator('main tbody tr:visible').filter({ hasText: num }).first();
const tickRow = async (num) => { const r = row(num); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1200); };
// New Customer Payment window: Cash, then Make Payment (p44: the method's label click is intercepted — click its input)
const payWindow = async (title) => { const d = dlg().last(); const txt = norm(await d.innerText()).slice(0, 900); await snap('pay-window', [{ loc: d, text: title }], title);
  await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => p.locator('.q-menu:visible .q-item').first().click()); await p.waitForTimeout(800);
  await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await p.waitForTimeout(5000); return { window: txt, toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), open: await dlg().count() }; };
// QuickBooks invoice search with retries (the sync runs in the background): want=true waits until it is there, want=false until it is gone
const qInv = async (num, want, o = {}) => { let q; for (let i = 0; i < 4; i++) { q = await Q.invoice(num, want, o); if (q.found === want) break; await sleep(30000); } return q; };
const psFin = async (k, title) => { await u.openJob(`/parts/part-sale/${S[k].id}/part-requests`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
  const ci = p.locator('button:visible', { hasText: 'Create Invoice' }); const n = await ci.count(); await snap('ps-finance', [{ loc: ci, kind: n ? 'good' : 'bad', text: n ? '"Create Invoice"' : 'no "Create Invoice"' }], title); return n; };
const psInvoice = async (k, title) => { const rounds = []; for (let i = 0; i < 8; i++) { const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first();
    if (await dlg().count()) { const btn = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Pick All|Complete All Lines|Mark Reviewed|Pick|Confirm|Yes|OK|Save)\s*$/i }).first(); const t = (await btn.innerText().catch(() => '')).trim(); rounds.push('dlg:' + t); if (t) await btn.click().catch(() => {}); else await p.keyboard.press('Escape'); await p.waitForTimeout(3500); continue; }
    if ((await ci.count()) && (await ci.isEnabled())) { rounds.push('createInvoice'); await ci.click(); await p.waitForTimeout(7000); for (let j = 0; j < 3 && await dlg().count(); j++) { await p.keyboard.press('Escape'); await p.waitForTimeout(1000); } break; } rounds.push('stuck'); break; }
  const v = await view(a, S[k].id); const r = { rounds, status: v.status, number: v.display_number, total: v.total_cost, invoice_id: v.invoice_id, bill_to: v.bill_to_company_name };
  await p.reload(); await p.waitForTimeout(4000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click().catch(() => {}); await p.waitForTimeout(4000);
  await snap('ps-invoiced', [{ loc: p.locator('main').getByText(/Invoice\s*#|Invoiced|Total/i), kind: r.invoice_id ? 'good' : 'bad', text: r.invoice_id ? `invoice ${r.number}` : 'no invoice' }], title); return r; };
// a row's button on the Unexported report ("Export" / "Mark As Exported"), with any confirm window
// match: use IR(n) for an invoice row (see IR above)
const uxButton = async (match, label, title) => { await u.s.go('/reports/unexported-items'); await p.waitForTimeout(7000); const tr = p.locator('main tr').filter({ hasText: match }).first(); const b = tr.locator('button').filter({ hasText: new RegExp('^\\s*' + label + '\\s*$', 'i') }).first();
  const n = await b.count(); const rowText = norm(await tr.innerText().catch(() => '')); await snap('ux-' + label.replace(/\W+/g, '-').toLowerCase(), [{ loc: b, kind: n ? 'good' : 'bad', text: `"${label}"` }], title); if (!n) return { clicked: false, row: norm(await tr.innerText().catch(() => '')) };
  await b.click(); await p.waitForTimeout(3000); let conf = null; if (await dlg().count()) { conf = norm(await dlg().last().innerText()).slice(0, 300); await snap('ux-confirm', [{ loc: dlg().last(), text: 'Confirm' }], 'The confirm window'); const ok = dlg().last().locator('button').filter({ hasText: /^\s*(Yes|Confirm|OK|Mark As Exported|Export|Continue)\s*$/i }).last(); await ok.click().catch(() => {}); await p.waitForTimeout(4000); }
  return { clicked: true, row: rowText, confirm: conf, toasts: (await p.locator('.q-notification').allInnerTexts().catch(() => [])).map(norm) }; };
// 10 Dec 2026 trap: a waiting PAYMENT row also contains its invoice number (in its reason) and is listed ABOVE the invoice — match rows by type + number
// (hasText matches textContent, which has NO space between cells: "TodayInvoice CreateS12289-…")
const IR = (n) => new RegExp(`Invoice Create\\s*${n}`); const PR = (n) => new RegExp(`Payment Create\\s*\\S*.*${n}`);
const RQ = (P) => new RegExp(`QuickBooks customer ${P} is already linked to another ShopView customer\\.`);
const T = {
  async 296808() { const k = 'BT-S17-3'; F('s1', await fin(k, `Work order BT-S17-3 (${S['BT-S17-3'].number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(k, 'Invoice created in ShopView, billed to "BT-S17-3 Twin Fleet"'); F('s2', inv); F('s3api', await waitUx(inv.number, true, 150));
    F('s3', await unexported('QB Unexported report: the invoice waits with the "already linked" reason', [{ match: IR(inv.number), want: RQ('BT-S17-3 Twin Fleet'), label: 'reason: "QuickBooks customer BT-S17-3 Twin Fleet is already linked to another ShopView customer."; customer BT-S17-3 Twin Fleet' }]));
    const q = await Q.invoice(inv.number, true, { searchTitle: `QuickBooks: search for ${inv.number} - no invoice`, searchMarks: [{ text: /No results found/i, label: 'No results' }] }); F('s4', { found: q.found, list: q.searchText });
    const c = await Q.customer('BT-S17-3 Twin Fleet', { detailTitle: 'QuickBooks customer "BT-S17-3 Twin Fleet", Transaction List: no S12289-20260' }); F('s5', { id: c.id, url: c.url, has: (c.detailText || '').includes(inv.number), text: (c.detailText || '').slice(0, 2500) }); },
  async 296814() { const k = 'BT-S17-7', L = 'BT-S17-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest'; F('vw', await p.evaluate(() => [innerWidth, devicePixelRatio])); F('s1', await fin(k, `Work order BT-S17-7 (${S['BT-S17-7'].number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(k, `Invoice created in ShopView, billed to "${L}"`); F('s2', inv); F('s3api', await waitUx(inv.number, true, 150));
    F('s3', await unexported('QB Unexported report: the long name stays inside its cell', [{ match: IR(inv.number), want: RQ(L), label: 'reason with the long name, inside its own cell' }]));
    F('s3cells', await p.locator('main tr').filter({ hasText: inv.number }).first().evaluate((tr) => { const W = innerWidth; const cells = [...tr.querySelectorAll('td')]; return { W, tableRight: Math.round(tr.closest('table').getBoundingClientRect().right), scrollX: document.scrollingElement.scrollWidth > W,
      heads: [...tr.closest('table').querySelectorAll('th')].map((h) => { const r = h.getBoundingClientRect(); return [h.innerText.trim(), Math.round(r.left), Math.round(r.right)]; }),
      cells: cells.map((c, i) => { const r = c.getBoundingClientRect(); const kids = [...c.querySelectorAll('*')].map((e) => e.getBoundingClientRect()); const maxR = Math.max(r.right, ...kids.map((x) => x.right)); const maxB = Math.max(r.bottom, ...kids.map((x) => x.bottom));
        const nx = cells[i + 1]?.getBoundingClientRect(); return { t: c.innerText.trim().slice(0, 90), l: Math.round(r.left), r: Math.round(r.right), top: Math.round(r.top), b: Math.round(r.bottom), sw: c.scrollWidth, cw: c.clientWidth, spillsRight: maxR > r.right + 1, spillsDown: maxB > r.bottom + 1, overlapsNext: nx ? maxR > nx.left + 1 : false }; }) }; })); },
  async 296815() { const k = 'BT-S17-9'; F('s1', await fin(k, `Work order BT-S17-9 (${S['BT-S17-9'].number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice(k, 'Invoice created in ShopView ($100.00, billed to "BT-S17-9 Twin Fleet")'); F('s2', inv);
    await tab('BT-S17-9 Twin', 'Invoices'); await tickRow(inv.number); await snap('twin-invoices', [{ loc: row(inv.number), text: `${inv.number} ticked, $100.00` }], '"BT-S17-9 Twin Fleet" - Invoices tab, the invoice ticked');
    await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const pay = await payWindow('New Customer Payment - $100.00 from BT-S17-9 Twin Fleet'); F('s3', { ...pay, after: await view(a, S[k].id).then((v) => v.invoice_balance) });
    await snap('paid', [{ loc: p.locator('.q-notification').first(), text: 'Payment recorded' }], 'Payment recorded; the invoice is paid'); F('s4api', await waitUx(inv.number, true, 120)); await sleep(30000);
    F('s4', await unexported('QB Unexported report: the invoice and its $100.00 payment both wait', [{ match: IR(inv.number), want: RQ('BT-S17-9 Twin Fleet'), label: 'invoice: "already linked" reason' }, { match: `Waiting for invoice ${inv.number} to be sent to QuickBooks. It is sent once that invoice is.`, label: `payment: "Waiting for invoice ${inv.number} to be sent…"` }]));
    const c = await Q.customer('BT-S17-9 Twin Fleet', { detailTitle: 'QuickBooks customer "BT-S17-9 Twin Fleet", Transaction List: neither the invoice nor a $100.00 payment' }); F('s5', { id: c.id, has: (c.detailText || '').includes(inv.number), text: (c.detailText || '').slice(0, 2500) });
    F('s6_9', await custEdit('BT-S17-9 Twin', 'BT-S17-9 Payer Unique'));
    F('s10', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export on ${inv.number}`)); await sleep(60000);
    F('s11', await unexported('QB Unexported report again: neither the invoice nor its payment is listed', [{ match: inv.number, absent: true, label: `${inv.number} not listed` }, { match: `Waiting for invoice ${inv.number}`, absent: true, label: 'payment not listed' }]));
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /PAID|Paid|Balance due/i, label: 'paid' }] }); F('s12', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, detail: (q.detailText || '').slice(0, 1500) });
    const c2 = await Q.customer('BT-S17-9 Twin Fleet', { detailTitle: 'QuickBooks customer "BT-S17-9 Twin Fleet" still has neither' }); F('s12b', { has: (c2.detailText || '').includes(inv.number), text: (c2.detailText || '').slice(0, 2500) }); },
  async '296815b'() { const k = 'BT-S17-9'; const inv = facts.s2; // steps 6–12 after the 10 Dec stop at the rename (facts s1–s5 kept)
    F('s6_9', await custEdit('BT-S17-9 Twin', 'BT-S17-9 Payer Unique'));
    F('s10', await uxButton(IR(inv.number), 'Export', `QB Unexported report: Export on ${inv.number}`)); await sleep(60000);
    F('s11', await unexported('QB Unexported report again: neither the invoice nor its payment is listed', [{ match: IR(inv.number), absent: true, label: `${inv.number} not listed` }, { match: `Waiting for invoice ${inv.number}`, absent: true, label: 'payment not listed' }]));
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /PAID|Paid|Balance due/i, label: 'paid' }] }); F('s12', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total, url: q.url });
    const c2 = await Q.customer('BT-S17-9 Twin Fleet', { detailTitle: 'QuickBooks customer "BT-S17-9 Twin Fleet" still has neither' }); F('s12b', { has: (c2.detailText || '').includes(inv.number), text: (c2.detailText || '').slice(0, 2500) }); },
  async 296816() { const n1 = S['BT-S17-10-1'].number, n2 = S['BT-S17-10-2'].number; await tab('BT-S17-10 Twin', 'Invoices');
    F('s1', await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()))); await snap('tab', [{ loc: row(n1), text: `${n1} - Customer BT-S17-10 Fleet` }, { loc: row(n2), text: n2 }], '"BT-S17-10 Twin Fleet" - Invoices tab');
    await tickRow(n1); await snap('tick1', [{ loc: row(n1), text: 'ticked' }], `${n1} ticked`); await tickRow(n2); await snap('tick2', [{ loc: row(n2), text: 'ticked' }], `${n2} ticked`);
    await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const pay = await payWindow('New Customer Payment - both invoices, $180.00'); F('s4_5', pay);
    await p.reload(); await p.waitForTimeout(5000); F('s5', { b1: (await view(a, S['BT-S17-10-1'].id)).invoice_balance, b2: (await view(a, S['BT-S17-10-2'].id)).invoice_balance }); await snap('after', [{ loc: row(n1), text: 'Balance $0.00' }, { loc: row(n2), text: 'Balance $0.00' }], 'Both invoices Balance $0.00');
    await sleep(60000); F('s6', await unexported('QB Unexported report: the $180.00 payment waits as a whole', [{ match: `Waiting for invoice ${n1} to be sent to QuickBooks. It is sent once that invoice is.`, label: `$180.00 payment: "Waiting for invoice ${n1}…"` }, { match: IR(n1), want: RQ('BT-S17-10 Twin Fleet'), label: `${n1}: "already linked" reason` }]));
    F('s6api', (await uxApi()).filter((x) => /BT-S17-10/.test(x.customer || '')).map((x) => ({ type: x.type, number: x.number, reason: x.errorMessage })));
    const c = await Q.customer('BT-S17-10 Twin Fleet', { detailTitle: `QuickBooks customer "BT-S17-10 Twin Fleet": ${n2} $80.00 still unpaid, no $180.00 payment` }); F('s7', { has2: (c.detailText || '').includes(n2), has1: (c.detailText || '').includes(n1), text: (c.detailText || '').slice(0, 2500) }); },
  async 296817() { const n = S['BT-S17-11'].number;
    F('s1', await unexported('QB Unexported report: the invoice and its $100.00 payment', [{ match: IR(n), want: RQ('BT-S17-11 Twin Fleet'), label: `${n}: "already linked" reason` }, { match: PR(n), want: new RegExp(`Waiting for invoice ${n} to be sent to QuickBooks\\. It is sent once that invoice is\\.`), label: 'payment: "Waiting for invoice…"' }]));
    F('s2', await uxButton(IR(n), 'Mark As Exported', `Mark As Exported on ${n}`)); await sleep(15000);
    F('s3', await unexported('QB Unexported report reloaded: the invoice is gone, the payment has the new reason', [{ match: RQ('BT-S17-11 Twin Fleet'), absent: true, label: `${n} no longer listed` }, { match: PR(n), absent: false, want: /Invoice S12289-\d+ was marked as exported, so this payment is not sent automatically\. Export it or mark it as exported\./, label: `payment: "Invoice ${n} was marked as exported, so this payment is not sent automatically. Export it or mark it as exported."` }]));
    F('s3api', (await uxApi()).filter((x) => /BT-S17-11/.test(x.customer || '')).map((x) => ({ type: x.type, number: x.number, reason: x.errorMessage })));
    const c = await Q.customer('BT-S17-11 Twin Fleet', { detailTitle: `QuickBooks customer "BT-S17-11 Twin Fleet": neither ${n} nor the $100.00 payment` }); F('s4', { has: (c.detailText || '').includes(n), text: (c.detailText || '').slice(0, 2500) }); },
  async 296806() { const pre = await Q.customerById('100000184', { title: 'Before the test: the QuickBooks customer record of "BT-S17-1 Payer" (id 100000184)' }); F('pre', { text: pre.text.slice(0, 800) });
    F('s1_4', await custEdit('BT-S17-1 Payer', 'BT-S17-1 Payer Renamed')); F('s5', await fin('BT-S17-1', `Work order BT-S17-1 (${S['BT-S17-1'].number}), Finance tab: "Create Invoice"`));
    const inv = await createInvoice('BT-S17-1', 'Invoice created; its total is noted'); F('s6', inv); F('s6ux', await waitUx(inv.number, false, 120));
    const q = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }, { text: /^\$[\d,]+\.\d\d$/, label: 'total' }] }); F('s7', { found: q.found, listCustomer: q.listCustomer, listAmount: q.listAmount, customer: q.customer, total: q.total });
    F('s8', await psFin('BT-S17-1 PS', 'Part sale BT-S17-1 (P12289-476), Finance tab: "Create Invoice"')); const ps = await psInvoice('BT-S17-1 PS', 'Part sale invoice created'); F('s9', ps); F('s9ux', await waitUx(ps.number, false, 120));
    const q2 = await qInv(ps.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }] }); F('s10', { found: q2.found, listCustomer: q2.listCustomer, listAmount: q2.listAmount, customer: q2.customer, total: q2.total });
    const rec = await Q.customerById('100000184', { title: 'The same QuickBooks record (id 100000184) now holds both invoices' }); F('s7_10rec', { hasWO: rec.text.includes(inv.number), hasPS: rec.text.includes(ps.number), text: rec.text.slice(0, 1500) });
    const c = await Q.customer('BT-S17-1 Payer', { listTitle: 'QuickBooks customers matching "BT-S17-1 Payer": only one record' }); F('s11', { mentions: c.mentions, id: c.id }); },
  async 296807() { const pre = await Q.customer('BT-S17-2 Payer', { listTitle: 'Before the test: QuickBooks has one customer "BT-S17-2 Payer"' }); F('pre', { mentions: pre.mentions, id: pre.id });
    F('s1', await fin('BT-S17-2-1', `Work order BT-S17-2-1 (${S['BT-S17-2-1'].number}), Finance tab: "Create Invoice"`)); const i1 = await createInvoice('BT-S17-2-1', 'Invoice created, billed to "BT-S17-2 Payer"'); F('s2', i1); F('s2ux', await waitUx(i1.number, false, 120));
    const q1 = await qInv(i1.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }] }); F('s3', { found: q1.found, listCustomer: q1.listCustomer, customer: q1.customer, total: q1.total });
    const r1 = await Q.customerById(pre.id || '70', { title: `QuickBooks record ${pre.id || '70'} ("BT-S17-2 Payer") holds ${i1.number}` }); F('s3rec', { has: r1.text.includes(i1.number) });
    F('s4_7', await custEdit('BT-S17-2 Payer', 'BT-S17-2 Payer Renamed')); F('s8', await fin('BT-S17-2-2', `Work order BT-S17-2-2 (${S['BT-S17-2-2'].number}), Finance tab: "Create Invoice"`));
    const i2 = await createInvoice('BT-S17-2-2', 'Second invoice created (the payer bills itself)'); F('s9', i2); F('s9ux', await waitUx(i2.number, false, 120));
    const q2 = await qInv(i2.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer' }] }); F('s10', { found: q2.found, listCustomer: q2.listCustomer, customer: q2.customer, total: q2.total });
    const r2 = await Q.customerById(pre.id || '70', { title: `The same QuickBooks record ${pre.id || '70'} holds both invoices` }); F('s10rec', { has1: r2.text.includes(i1.number), has2: r2.text.includes(i2.number) });
    const c = await Q.customer('BT-S17-2 Payer', { listTitle: 'QuickBooks customers matching "BT-S17-2 Payer": no new customer' }); F('s10b', { mentions: c.mentions, id: c.id });
    F('s11', await unexported('QB Unexported report: neither invoice is listed', [{ match: i1.number, absent: true, label: `${i1.number} not listed` }, { match: i2.number, absent: true, label: `${i2.number} not listed` }])); },
  async 296809() { const k = 'BT-S17-4', num = S[k].number; await u.openJob(`/workorders/${S[k].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
    await snap('finance', [{ loc: p.locator('main').getByText(/Invoice/i).first(), text: `invoice ${num}` }], `Work order BT-S17-4 (${num}), Finance tab: the invoice`);
    await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await p.waitForTimeout(2500);
    await snap('reverse-confirm', [{ loc: dlg().last(), text: 'Reverse' }], 'Reverse the invoice'); await dlg().last().locator('button').filter({ hasText: /^\s*Reverse\s*$/ }).last().click().catch(() => {}); await p.waitForTimeout(6000);
    const v2 = await view(a, S[k].id); F('s2', { status: v2.status, invoice: v2.invoice_id }); await snap('reversed', [{ loc: p.locator('main').getByText(/Complete/).first(), text: 'Complete' }], 'Work order BT-S17-4 is back to Complete');
    const q = await qInv(num, false, { searchTitle: `QuickBooks: search for ${num} - the invoice was deleted`, searchMarks: [{ text: /No results found/i, label: 'No results' }] }); F('s3', { found: q.found, list: q.searchText });
    await u.openJob(`/workorders/${S[k].id}`); await p.waitForTimeout(1500); const BT = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
    F('s4', { text: norm(await BT.innerText()), locked: await BT.locator('input').first().isDisabled().catch(() => null) }); await snap('billto', [{ loc: BT, text: 'Bill To - BT-S17-4 Payer, not locked' }], 'Customer card: "Bill To" reads BT-S17-4 Payer');
    await BT.click(); await p.waitForTimeout(2000); F('s5', await p.locator('.q-menu:visible .q-item').count()); await snap('list', [{ loc: p.locator('.q-menu:visible').first(), text: 'The list opens' }], 'The Bill To list opens');
    await BT.locator('input').fill('BT-S17-4 New Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S17-4 New Payer' }).first().click(); await p.waitForTimeout(3500);
    F('s6', norm(await BT.innerText())); await snap('picked', [{ loc: BT, text: 'Bill To - BT-S17-4 New Payer' }], '"Bill To" reads BT-S17-4 New Payer');
    F('s7', await fin(k, 'Finance tab: "Create Invoice"')); const inv = await createInvoice(k, 'Invoice created again'); F('s8', { ...inv, same: inv.number === num }); F('s8ux', await waitUx(inv.number, false, 120));
    const q2 = await qInv(inv.number, true, { detailMarks: [{ sel: CUST_INPUT, label: 'Customer: BT-S17-4 New Payer' }] }); F('s9', { found: q2.found, listCustomer: q2.listCustomer, customer: q2.customer, total: q2.total, url: q2.url }); },
};
for (const i of ONLY) { try { begin(i); await T[i](); } catch (e) { F('error', String(e.stack || e).slice(0, 600)); } }
await u.close?.(); await Q.close?.(); process.exit(0);

// s18.mjs — 10 Dec 2026, Bill To run 62 section 18 (AccountingHub), ON SCREEN on the QA site qb1 at Fort Worth Fleet Center. AccountingHub was switched on
// for the organization by the developer (13:03 UTC) and taken live with its own onboarding page (p94: Sync catalogs → Go live, "New activity is connected").
// The QA lead (10 Dec): test AccountingHub at https://qb1.qa.shopview.com/accounting. Records seedA.json (seedacct.mjs). AccountingHub shows a ShopView invoice
// S12289-NNNNN as "S-NNNNN" (p95/p96) — rows are matched on the last five digits. Pictures + marks → ev/<item>/, facts → ev/<item>/facts18.json.
// Usage: ONLY=296818,296820 node s18.mjs
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); /* seedP = portal records (296803) */ const S = { ...JSON.parse(fs.readFileSync('seedP.json')), ...JSON.parse(fs.readFileSync('seedA.json')) }; const a = await session();
const u = await ui(); const { p, snap, norm } = u; const dlg = () => p.locator('.q-dialog:visible'); const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let facts = {}, item = null; const F = (k, v) => { facts[k] = v; fs.writeFileSync(`ev/${item}/facts18.json`, JSON.stringify(facts, null, 1)); console.log(item, k, JSON.stringify(v).slice(0, 400)); };
const begin = (i) => { if (/[b-z]$/.test(i)) { item = i.slice(0, -1); try { facts = JSON.parse(fs.readFileSync(`ev/${item}/facts18.json`, 'utf8')); } catch { facts = {}; } u.resume(item); } else { item = i; facts = {}; u.test(i); } };
const tail = (num) => String(num).split('-').pop();
// ---- ShopView steps (same as s16.mjs) ----
const finTab = async (k) => { await u.openJob(`/workorders/${S[k].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500); };
const fin = async (k, title) => { await finTab(k); const ci = p.locator('button:visible', { hasText: 'Create Invoice' }); const n = await ci.count();
  await snap('finance', [{ loc: ci, kind: n ? 'good' : 'bad', text: n ? '"Create Invoice"' : 'no "Create Invoice"' }], title); return n; };
const createInvoice = async (k, title) => { const rounds = [];
  for (let i = 0; i < 8; i++) { const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first();
    if (await dlg().count()) { const btn = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Pick All|Complete All Lines|Mark Reviewed|Pick|Confirm|Yes|OK|Save)\s*$/i }).first(); const t = (await btn.innerText().catch(() => '')).trim();
      rounds.push('dlg:' + (t || norm(await dlg().last().innerText().catch(() => '')).slice(0, 60))); if (t) await btn.click().catch(() => {}); else await p.keyboard.press('Escape'); await p.waitForTimeout(3500); continue; }
    if ((await ci.count()) && (await ci.isEnabled())) { rounds.push('createInvoice'); await ci.click(); await p.waitForTimeout(7000); for (let j = 0; j < 3 && await dlg().count(); j++) { rounds.push('closed:' + norm(await dlg().last().innerText().catch(() => '')).slice(0, 50)); await p.keyboard.press('Escape'); await p.waitForTimeout(1000); } break; }
    const mr = p.locator('button:visible:enabled', { hasText: /Mark Reviewed/i }).first(); if (await mr.count()) { rounds.push('markReviewed'); await mr.click(); await p.waitForTimeout(3500); continue; }
    rounds.push('stuck'); break; }
  const v = await view(a, S[k].id); const r = { rounds, status: v.status, number: v.display_number, total: v.total_cost, balance: v.invoice_balance, invoice_id: v.invoice_id, bill_to: v.bill_to_company_name };
  await p.reload(); await p.waitForTimeout(4000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click().catch(() => {}); await p.waitForTimeout(4000);
  await snap('invoiced', [{ loc: p.locator('main').getByText(/Invoice\s*#|Invoiced|Total/i), kind: r.invoice_id ? 'good' : 'bad', text: r.invoice_id ? `invoice ${r.number}, total $${Number(r.total).toFixed(2)}${r.balance !== r.total ? `, balance $${Number(r.balance).toFixed(2)}` : ''}` : 'no invoice' }], title); return r; };
const tab = async (cid, t) => { await u.custPage(cid); await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(4500); };
const row = (num) => p.locator('main tbody tr:visible').filter({ hasText: num }).first();
const tickRow = async (num) => { const r = row(num); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1200); };
const payWindow = async (title) => { const d = dlg().last(); const txt = norm(await d.innerText()).slice(0, 900); await snap('pay-window', [{ loc: d, text: title }], title);
  await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => p.locator('.q-menu:visible .q-item').first().click()); await p.waitForTimeout(800);
  await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await p.waitForTimeout(5000); return { window: txt, toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), open: await dlg().count() }; };
const finMenu = async (label) => { await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: new RegExp('^\\s*' + label + '\\s*$') }).first().click(); await p.waitForTimeout(2500); };
const billToField = () => p.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
// ---- AccountingHub (https://qb1.qa.shopview.com/accounting) ----
const ahInvoices = async (num, title, wantRows = 1) => { let n = 0; for (let t = 0; t < 20; t++) { await u.s.go('/accounting/sales/invoices'); await p.waitForTimeout(8000); n = await p.locator('main tbody tr').filter({ hasText: `S-${tail(num)}` }).count(); if (n >= wantRows) break; await sleep(25000); } /* 10 Dec: right after Go live AccountingHub imports ~6,400 old records first, so new ones can take minutes */
  const rows = p.locator('main tbody tr').filter({ hasText: `S-${tail(num)}` }); const texts = (await rows.allInnerTexts()).map(norm);
  await snap('ah-invoices', texts.length ? texts.map((t, i) => ({ loc: rows.nth(i), text: t.replace(/\s+/g, ' ').slice(0, 90) })) : [{ loc: p.locator('main table').first(), kind: 'bad', text: `no S-${tail(num)} in AccountingHub` }], title); return texts; };
const ahInvoiceOpen = async (num, title, i = 0) => { const r = p.locator('main tbody tr').filter({ hasText: `S-${tail(num)}` }).nth(i); if (!(await r.count())) return { found: false }; await r.click(); await p.waitForTimeout(8000);
  const text = norm(await p.locator('main').innerText()); const cust = (text.match(/Customer (.+?) Location/) || [])[1]; const total = (text.match(/Total (\$[\d,.]+)/) || [])[1]; const bal = (text.match(/Balance due (\$[\d,.]+)/) || [])[1];
  await snap('ah-invoice', [{ loc: p.locator('main').getByText(/^Customer$/).first().locator('xpath=..'), text: `Customer: ${cust}` }, { loc: p.locator('main').getByText(/^Total$/).last().locator('xpath=..'), text: `Total ${total}` }], title);
  return { found: true, url: p.url(), customer: cust, total, balance: bal, text: text.slice(0, 1500) }; };
const ahCustomer = async (name, title, want) => { for (let t = 0; want && t < 15; t++) { const r0 = await ahCustomerRead(name); if (r0.found && want.every((w) => r0.text.includes(w))) break; await sleep(40000); } return ahCustomerRead(name, title); };
const ahCustomerRead = async (name, title) => { await u.s.go('/accounting/sales/customers'); await p.waitForTimeout(8000); await p.locator('main input:visible').first().fill(name); await p.waitForTimeout(5000);
  const r = p.locator('main tbody tr').filter({ hasText: new RegExp(`^\\s*${name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(\\s|$)`) }).first(); const found = (await p.locator('main tbody tr').filter({ hasText: name }).count()) > 0;
  if (!found) { if (!title) return { found: false, text: '' }; await snap('ah-customers', [{ loc: p.locator('main table').first(), text: `no AccountingHub customer "${name}"` }], title); return { found: false, list: norm(await p.locator('main').innerText()).slice(0, 600) }; }
  await p.locator('main tbody tr').filter({ hasText: name }).first().click(); await p.waitForTimeout(8000); const text = norm(await p.locator('main').innerText()); if (!title) return { found: true, text };
  const hist = p.locator('main').getByText(/Transaction History/).first().locator('xpath=ancestor::*[.//table][1]').locator('table').first();
  await snap('ah-customer', [{ loc: p.locator('main').getByText(/Open balance/).first().locator('xpath=..'), text: (text.match(/Open balance (\$[\d,.]+)/) || ['', ''])[0] }, { loc: hist, text: 'Transaction History' }], title);
  return { found: true, url: p.url(), open: (text.match(/Open balance (\$[\d,.]+)/) || [])[1], history: (text.split('DATE TYPE REFERENCE AMOUNT BALANCE STATUS')[1] || '').trim().slice(0, 900) }; };
const ahAging = async (title, names) => { const d = new Date().toISOString().slice(0, 10); await u.s.go(`/accounting/reports/ar-aging-summary?as_of=${d}`); await p.waitForTimeout(9000); const text = norm(await p.locator('main').innerText()); const out = {};
  const m = []; for (const [nm, want] of names) { const r = p.locator('main tr').filter({ hasText: nm }); const n = await r.count(); out[nm] = n ? norm(await r.first().innerText()) : ''; m.push({ loc: n ? r.first() : p.locator('main thead').first(), kind: (want ? n > 0 : n === 0) ? 'good' : 'bad', text: n ? out[nm] : `no row for ${nm} (whole list checked)` }); }
  const first = p.locator('main tr').filter({ hasText: names.find(([, w]) => w)?.[0] || '§' }).first(); if (await first.count()) { await first.scrollIntoViewIfNeeded(); await p.waitForTimeout(800); } /* 10 Dec: after the first sync the report is long — bring the row on screen */
  await snap('ah-aging', m, title); return { rows: out, text: text.slice(0, 1200) }; };
// ---- the tests ----
const T = {
  async 296818() { const k = 'BT-S18-4'; F('s1', await fin(k, `Work order BT-S18-4 (${S[k].number}), Finance tab: "Create Invoice"`)); const inv = await createInvoice(k, 'Invoice created for $90.00 (BT-S18-4 Solo bills itself)'); F('s2', inv);
    F('s3list', await ahInvoices(inv.number, `AccountingHub > Invoices: S-${tail(inv.number)}`)); F('s3', await ahInvoiceOpen(inv.number, `AccountingHub invoice S-${tail(inv.number)}: customer and total`)); },
  async '296818b'() { const inv = facts.s2; F('s3list', await ahInvoices(inv.number, `AccountingHub > Invoices: S-${tail(inv.number)}`)); F('s3', await ahInvoiceOpen(inv.number, `AccountingHub invoice S-${tail(inv.number)}: customer and total`)); },
  async '296820b'() { const inv = facts.s2; F('s3list', await ahInvoices(inv.number, `AccountingHub > Invoices: S-${tail(inv.number)}`)); F('s3', await ahInvoiceOpen(inv.number, `AccountingHub invoice S-${tail(inv.number)}: customer and total`));
    F('s4_6', await ahAging('AccountingHub > All reports > AR aging, as of today', [['BT-S18-1 Payer', true], ['BT-S18-1 Fleet', false]])); },
  async '296821b'() { const num = S['BT-S18-2'].number; F('s8list', await ahInvoices(num, `AccountingHub > Invoices: every S-${tail(num)} entry`, 2));
    F('s8old', await ahCustomer('BT-S18-2 Payer', 'AccountingHub customer "BT-S18-2 Payer": the first invoice and its reversal', []));
    F('s8new', await ahCustomer('BT-S18-2 New Payer', 'AccountingHub customer "BT-S18-2 New Payer": the new invoice', [`S-${tail(num)}`])); },
  async '296822b'() { const inv = facts.s2; F('s4', await ahCustomer('BT-S18-3 Payer', 'AccountingHub customer "BT-S18-3 Payer": deposit, invoice and payment', [`S-${tail(inv.number)}`, 'Payment']));
    F('s5', await ahCustomer('BT-S18-3 Fleet', 'AccountingHub: "BT-S18-3 Fleet"')); },
  async '296819b'() { F('s3', await ahCustomer('BT-S18-5 Payer', 'AccountingHub customer "BT-S18-5 Payer": the invoice and the $20.00 credit', ['Credit']));
    F('s4', await ahCustomer('BT-S18-5 Fleet', 'AccountingHub: "BT-S18-5 Fleet"')); },
  async '296820c'() { F('s4_6c', await ahAging('AccountingHub > All reports > AR aging, as of today (scrolled to the payer)', [['BT-S18-1 Payer', true], ['BT-S18-1 Fleet', false]])); },
  async 296820() { const k = 'BT-S18-1'; F('s1', await fin(k, `Work order BT-S18-1 (${S[k].number}), Finance tab: "Create Invoice"`)); const inv = await createInvoice(k, 'Invoice created for $210.00, billed to "BT-S18-1 Payer"'); F('s2', inv);
    F('s3list', await ahInvoices(inv.number, `AccountingHub > Invoices: S-${tail(inv.number)}`)); F('s3', await ahInvoiceOpen(inv.number, `AccountingHub invoice S-${tail(inv.number)}: customer and total`));
    F('s4_6', await ahAging('AccountingHub > All reports > AR aging, as of today', [['BT-S18-1 Payer', true], ['BT-S18-1 Fleet', false]])); },
  async 296821() { const k = 'BT-S18-2', num = S[k].number; await finTab(k); await snap('finance', [{ loc: p.locator('main').getByText(/Invoice/i).first(), text: `invoice ${num}` }], `Work order BT-S18-2 (${num}), Finance tab: the invoice`);
    F('s0ah', await ahInvoices(num, `Before: AccountingHub > Invoices: S-${tail(num)} on BT-S18-2 Payer`)); await finTab(k);
    await finMenu('Reverse'); await snap('reverse-confirm', [{ loc: dlg().last().locator('button').filter({ hasText: /^\s*Reverse\s*$/ }).last(), text: 'Reverse' }], 'Reverse the invoice');
    await dlg().last().locator('button').filter({ hasText: /^\s*Reverse\s*$/ }).last().click().catch(() => {}); await p.waitForTimeout(6000);
    const v2 = await view(a, S[k].id); F('s2', { status: v2.status, invoice: v2.invoice_id }); await snap('reversed', [{ loc: p.locator('main').getByText(/^\s*Complete\s*$/).first(), text: 'Complete' }], 'Work order BT-S18-2 is back to Complete');
    await u.openJob(`/workorders/${S[k].id}`); await p.waitForTimeout(1500); const BT = billToField(); F('s3', { text: norm(await BT.innerText()), locked: await BT.locator('input').first().isDisabled().catch(() => null) });
    await snap('billto', [{ loc: BT, text: 'Bill To - BT-S18-2 Payer, not locked' }], 'Customer card: "Bill To" reads BT-S18-2 Payer');
    await BT.click(); await p.waitForTimeout(2000); F('s4', await p.locator('.q-menu:visible .q-item').count()); await snap('list', [{ loc: p.locator('.q-menu:visible').first(), text: 'The list opens' }], 'The Bill To list opens');
    await BT.locator('input').fill('BT-S18-2 New Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S18-2 New Payer' }).first().click(); await p.waitForTimeout(3500);
    F('s5', norm(await billToField().innerText())); await snap('picked', [{ loc: billToField(), text: 'Bill To - BT-S18-2 New Payer' }], '"Bill To" reads BT-S18-2 New Payer');
    F('s6', await fin(k, 'Finance tab: "Create Invoice"')); const inv = await createInvoice(k, 'Invoice created again'); F('s7', { ...inv, same: inv.number === num }); await sleep(30000);
    F('s8list', await ahInvoices(num, `AccountingHub > Invoices: every S-${tail(num)} entry`, 2));
    F('s8old', await ahCustomer('BT-S18-2 Payer', 'AccountingHub customer "BT-S18-2 Payer": the first invoice and its reversal', []));
    F('s8new', await ahCustomer('BT-S18-2 New Payer', 'AccountingHub customer "BT-S18-2 New Payer": the new invoice', [`S-${tail(num)}`])); },
  async 296822() { const k = 'BT-S18-3b'; await finTab(k); const dep = p.locator('main').getByText(/Deposit/i).first();
    await snap('finance', [{ loc: dep, text: '$50.00 deposit' }], `Work order BT-S18-3 (${S[k].number}), Finance tab: the $50.00 deposit`); F('s1', norm(await p.locator('main').innerText()).match(/.{0,80}Deposit.{0,120}/i)?.[0]);
    const inv = await createInvoice(k, 'Invoice created for $210.00 with the $50.00 deposit applied'); F('s2', inv);
    await tab(S['BT-S18-3 Payer'].id, 'Invoices'); await tickRow(inv.number); await snap('payer-invoices', [{ loc: row(inv.number), text: `${inv.number} ticked` }], '"BT-S18-3 Payer" - Invoices tab, the invoice ticked');
    await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const pay = await payWindow('New Customer Payment - $160.00 from BT-S18-3 Payer');
    F('s3', { ...pay, after: await view(a, S[k].id).then((v) => v.invoice_balance) }); await snap('paid', [{ loc: p.locator('.q-notification').first(), text: 'Payment recorded' }], 'Payment recorded; the invoice is paid'); await sleep(45000);
    F('s4', await ahCustomer('BT-S18-3 Payer', 'AccountingHub customer "BT-S18-3 Payer": deposit, invoice and payment', [`S-${tail(inv.number)}`, 'Payment']));
    F('s5', await ahCustomer('BT-S18-3 Fleet', 'AccountingHub: "BT-S18-3 Fleet"')); },
  async 296803() { const k = 'BT-S16-3'; F('s1', await fin(k, `Work order BT-S16-3 (${S[k].number}), Finance tab: "Create Invoice"`)); F('s2', await createInvoice(k, 'Invoice created, billed to "BT-S16-3 Payer"')); F('t', new Date().toISOString()); },
  async tkp1() { const k = 'BT-S16-3c'; await u.openJob(`/workorders/${S[k].id}`); await p.waitForTimeout(1500); const BT = billToField(); F('s0', norm(await BT.innerText()));
    await snap('billto-before', [{ loc: BT, text: 'Bill To: the customer itself' }], `Work order ${S[k].number} for "BT-S16-3 Fleet": Customer card, Bill To`);
    await BT.click(); await p.waitForTimeout(2000); await BT.locator('input').fill('BT-S16-3 Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*BT-S16-3 Payer\s*$/ }).first().click(); await p.waitForTimeout(3500);
    F('s1', norm(await billToField().innerText())); await snap('billto-picked', [{ loc: billToField(), text: 'Bill To: BT-S16-3 Payer (picked on screen)' }], '"Bill To" set to "BT-S16-3 Payer" on the Customer card');
    F('s2', await fin(k, 'Finance tab: "Create Invoice"')); F('s3', await createInvoice(k, 'Invoice created, billed to "BT-S16-3 Payer"')); F('t', new Date().toISOString()); },
  async 296819() { const k = 'BT-S18-5', num = S[k].number; await finTab(k); await snap('finance', [{ loc: p.locator('main').getByText(/Invoice/i).first(), text: `$100.00 invoice ${num}` }], `Work order BT-S18-5 (${num}), Finance tab: the $100.00 invoice`);
    await finMenu('Issue Credit'); const d = dlg().last(); const before = norm(await d.innerText().catch(() => '')); await snap('credit-window', [{ loc: d, text: 'Issue Credit' }], 'The Issue Credit window');
    await d.getByText('Parts are being returned').click(); await p.waitForTimeout(1500); /* p98: ticked by default (a parts return); unticked shows "$ Amount" */
    const inp = d.locator('input[aria-label="Amount"]').first(); await inp.fill('20.00'); await p.waitForTimeout(800); await d.locator('textarea[aria-label="Reason"]').first().fill('ZZAUTOTEST Bill To credit').catch(() => {});
    await snap('credit-filled', [{ loc: inp, text: '$20.00' }], 'Credit of $20.00 entered'); await d.locator('button:enabled').filter({ hasText: /^\s*(Issue Credit|Issue|Save|Create|Submit|Confirm)\s*$/i }).last().click(); await p.waitForTimeout(6000);
    F('s2', { window: before.slice(0, 600), toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), open: await dlg().count() }); await finTab(k);
    await snap('credited', [{ loc: p.locator('main').getByText(/Credit/i).first(), text: '$20.00 credit' }], 'Finance tab after the credit'); await sleep(45000);
    F('s3', await ahCustomer('BT-S18-5 Payer', 'AccountingHub customer "BT-S18-5 Payer": the invoice and the $20.00 credit', ['Credit']));
    F('s4', await ahCustomer('BT-S18-5 Fleet', 'AccountingHub: "BT-S18-5 Fleet"')); },
};
for (const i of Object.keys(T)) { if (ONLY.length && !ONLY.includes(i)) continue; begin(i); try { await T[i](); } catch (e) { F('error', String(e.stack || e).slice(0, 600)); } }
await u.close?.(); process.exit(0);

// 25 · Quick clicks right after a Bill To change — five TMS run 62 cases added 18 Dec 2026 (TMS cases 10006545–10006549, run items 667278–667282).
// One test per manual case, TMS case id FIRST. Source of every expected result: the manual cases in TMS run 62 (https://tms.shopview.com/runs/62),
// which follow the Bill To PRD (Confluence 1003585538) and its stories SV-12309 (Bill To on the work order card), SV-12305 (locked Bill To —
// invoiced and deposits), SV-12307 (invoicing to the Bill To), SV-12312 (Credit Hold on the payer). 10006545 carries the TMS marker
// "EXPECT FAIL (SV-14445)": https://shopview.atlassian.net/browse/SV-14445 — at step 5 the warning closes, no invoice is made and no message shows.
// The Expected lines quoted per step below are the cases' expected results as given to this file's author (not re-read from TMS while writing it).
//
// Rule 115 note: these five were written as specs before a passed hand run of each; they are the hand run (the script IS the probe). Judge the first
// run from its FACT lines and step pictures before counting a result.
//
// "Straight away" = NO pause between the Bill To pick and the next click: the next click is sent without waiting for the Bill To save to finish.
// Playwright's own click still waits until the button can take a click (visible, enabled) — as a person's click would only "take" then.
//
// FACT lines: every test prints `FACT <case> <key> <json>` (window opened?, each message's text and the count, the invoice/deposit read back through
// the app's own calls, the Bill To read back, the Bill To saves and invoice-create requests the page sent) so a person can judge a run from the log.
//
// TRAPS encoded below:
//  - A work-order discount needs a QuickBooks discount item for the location the session is SWITCHED to (the check reads the current location, not
//    the work order's). On Staging "Staging Lethbridge" and "Staging Heavy Duty" have none; "US Location" has one. So 10006545 runs in its own
//    describe block at BT_DISCOUNT_WORKPLACE (default "US Location") — Playwright gives it its own sign-in there (test.use({ workplace }), as file 08).
//  - US Location has no canned lines: every job here gets one fixed-price $100 part line (lines/create), and a line needs a tech story before Complete
//    (completeLines does both).
//  - Header / Finance Create Invoice is disabled until the work order has a contact ("Contact must be selected…"): workOrder() sets one.
//  - SV-14445 facts (Staging v26.50.3-d33536d, 18 Dec): at normal speed the app LOCKS the Bill To picker while Create Invoice runs its checks, and the
//    "Discount exceeds subtotal" warning's backdrop covers the page — a person cannot pick a Bill To while the warning is open. The test still TRIES
//    step 4 as written and records whether the picker opened and whether a Bill To save was sent; if no pick could be made the run is NOT judged
//    (skipped with the facts — it never counts as a pass for a race that did not happen).
//  - After a Bill To pick, Create Invoice is greyed until the save ends (~0.3 s). A click on a greyed button does nothing; 10006548 records whether the
//    button was greyed at the moment of the click.
//  - Create Invoice opens "New Customer Payment": NEVER close it (closing cancels the invoice, L0789) — settleAfterCreateInvoice() reloads instead.
//  - Messages (toasts) fade after ~10 s and a reload clears them: a watcher in the page records every message the moment it appears, so the count
//    ("one toast, no second") is read from the record, not from whatever is still on screen. The app's own connection message ("Part of the page
//    failed to load") is not a Bill To message and is left out of the count.
//  - A locked Bill To uses CSS capitalize: names are compared on textContent, never innerText; "read-only" = no drop-down arrow (as file 05), with the
//    arrow proved present on the editable field first (positive control).
//  - Negative checks ("none on Payer's tab", "no second toast", "no invoice") each have a positive control first (the same locator finds the row on
//    the other customer's tab; the first toast is seen; the work order is read back by the same call).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, workOrder, billTo, completeLines, view, call, nm } from '../fixtures/api.js';
import { openCustomer, woBillTo, dlg, norm, reloadPage, settleAfterCreateInvoice, clickCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf, blockOf } from '../fixtures/pdf.js';
import type { Page, Request, Response } from 'playwright/test';

const HOLD = (payer: string) => `Cannot invoice. The Bill To customer, ${payer}, is on Credit Hold`;
const BT = woBillTo;
const body = (q: Page) => q.locator('body');
const ciBtn = (q: Page) => q.locator('button:visible', { hasText: 'Create Invoice' }).first();
const banner = (q: Page) => q.locator('main').getByText(/Cannot invoice\. The Bill To customer|This customer is on Credit Hold!/).first();
const card = (q: Page) => q.locator('.q-card').filter({ hasText: /Authorizer/ }).first();
const row = (q: Page, num: string) => q.locator('main tbody tr:visible').filter({ hasText: num });
const NOT_BILL_TO_MSG = /Part of the page failed to load|This section could not load/;
const fact = (c: string, k: string, v: unknown) => console.log(`FACT ${c} ${k} ${JSON.stringify(v)}`);

// ---- set-up (the app's own calls, as fixtures/api.ts) ----
/** One fixed-price $100 PART line (the body file 07 uses for "one $100 part"), authorised. */
async function partLine(s: any, id: string, amt = '100.00') {
  const r = await call(s, '/api/work-orders/lines/create', { work_order_id: id, line_name: 'ZZAUTOTEST part ' + amt, description: 'ZZAUTOTEST part ' + amt, time_estimate: '0', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: true, is_warranty: false, tech_story: '', fixed_line_total: amt, fixed_line_labor_price: '0', fixed_line_parts_price: amt, assigned_techs: [], another: false });
  if (r.status >= 300) throw new Error(`precondition: add the $${amt} part line: HTTP ${r.status} ${JSON.stringify(r.j).slice(0, 200)}`);
}
/** A whole-work-order Flat Amount discount — the call the "Add Work Order Fee / Discount" window (Type Discount, Flat Amount, "Add Discount") makes. */
async function woDiscount(s: any, id: string, amount: number) {
  const r = await call(s, '/api/work-orders/adjustments/add', { workOrderId: id, kind: 'discount', name: 'ZZAUTOTEST discount ' + amount, calculationType: 'flat', amount, scope: 'whole_wo', targetId: null, taxable: false, templateId: null });
  if (r.status >= 300) throw new Error(`precondition: add the $${amount} work order discount at this location: HTTP ${r.status} ${JSON.stringify(r.j).slice(0, 200)} — a discount needs a QuickBooks discount item for the location you are switched to (Staging: "US Location" has one; set BT_DISCOUNT_WORKPLACE)`);
}
type Seed = { id: string; number: string; F: string; P: string; NP: string; HP: string; f: string; p: string; np: string; hp: string };
/** Fleet + Payer (+ New Payer / Held Payer) on COD; a work order for Fleet with one $100 part line, Bill To = Payer, in the asked state. Read back. */
async function seed(s: any, c: string, k: string, o: { state: 'complete' | 'approved'; discount?: number; held?: boolean }): Promise<Seed> {
  const F = nm(`BT-${k} Fleet`), P = nm(`BT-${k} Payer`), NP = nm(`BT-${k} New Payer`), HP = nm(`BT-${k} Held Payer`);
  const f = await customer(s, F), p = await customer(s, P); const np = o.held ? '' : await customer(s, NP);
  let hp = ''; if (o.held) { hp = await customer(s, HP, null, { credit_term: 'Credit Hold' }); await setCustomer(s, hp, HP, { credit_term: 'Credit Hold' }); }
  const W = await workOrder(s, f, `BT-${k} Unit`); await billTo(s, W.id, p); await partLine(s, W.id);
  if (o.discount) await woDiscount(s, W.id, o.discount);
  if (o.state === 'complete') await completeLines(s, W.id);
  else { const r = await call(s, '/api/work-orders/change-status', { id: W.id, status: 'approved' }); if (r.status >= 300) throw new Error('precondition: approve: HTTP ' + r.status); }
  const w = await view(s, W.id);
  fact(c, 'seed', { wo: w.display_number, status: w.status, billTo: w.bill_to_company_name, invoice_id: w.invoice_id ?? null, adjustments: w.adjustmentsSummary ?? null, workplace: process.env.BT_WORKPLACE || null });
  expect(w.bill_to_company_name, 'precondition: the work order is billed to Payer').toBe(P);
  expect(String(w.status), `precondition: the work order is ${o.state}`).toMatch(new RegExp(o.state, 'i'));
  return { id: W.id, number: w.display_number || W.number, F, P, NP, HP, f, p, np, hp };
}

// ---- watching the page ----
/** Record every message (toast) the moment it appears, in the page itself (survives fading; a reload clears it — read it before reloading). */
async function watchToasts(q: Page) {
  await q.evaluate(() => { const w = window as any; w.__btToasts = []; if (w.__btObs) w.__btObs.disconnect(); const seen = new WeakSet<Element>(); const t0 = Date.now();
    const scan = () => document.querySelectorAll('.q-notification').forEach((n) => { if (seen.has(n)) return; const t = ((n as HTMLElement).innerText || '').replace(/\s+/g, ' ').trim(); if (!t) return; seen.add(n); w.__btToasts.push({ t, ms: Date.now() - t0 }); });
    w.__btObs = new MutationObserver(scan); w.__btObs.observe(document.body, { childList: true, subtree: true, characterData: true }); scan(); });
}
async function toastLog(q: Page): Promise<{ t: string; ms: number }[]> { return q.evaluate(() => (window as any).__btToasts || []).catch(() => []); }
const billToMsgs = (l: { t: string }[]) => l.filter((x) => !NOT_BILL_TO_MSG.test(x.t));
/** The Bill To saves and invoice creates this page sends (with the invoice ids answered). stop() removes the listeners (the page is shared). */
function track(q: Page) {
  const t0 = Date.now(); const out = { saves: [] as { ms: number; status?: number }[], creates: [] as { ms: number; status?: number; invoice_id?: string | null }[] };
  const onReq = (r: Request) => { if (r.method() !== 'POST') return; const u = r.url();
    if (u.includes('/api/work-orders/change-bill-to')) out.saves.push({ ms: Date.now() - t0 }); if (u.includes('/api/invoices/create')) out.creates.push({ ms: Date.now() - t0 }); };
  const onRes = (r: Response) => { if (r.request().method() !== 'POST') return; const u = r.url();
    const list = u.includes('/api/work-orders/change-bill-to') ? out.saves : u.includes('/api/invoices/create') ? out.creates : null; if (!list) return;
    const e = list.find((x) => x.status === undefined); if (!e) return; e.status = r.status();
    if (list === out.creates) r.json().then((j: any) => { (e as any).invoice_id = j?.data?.invoice_id ?? null; }).catch(() => { (e as any).invoice_id = null; }); };
  q.on('request', onReq); q.on('response', onRes);
  return { out, ms: () => Date.now() - t0, stop: () => { q.off('request', onReq); q.off('response', onRes); } };
}

// ---- screen actions ----
/** Step "expand the Customer card": open it when it is folded; the Bill To field must then be on screen. */
async function expandCard(q: Page) {
  const ex = card(q).locator('i').filter({ hasText: /^(expand_more|keyboard_arrow_down)$/ }).first();
  if (await ex.count() && await ex.isVisible().catch(() => false)) { await ex.click().catch(() => {}); await q.waitForTimeout(1200); }
  await expect(BT(q)).toBeVisible();
}
/** The Bill To the card shows (textContent: a locked Bill To is CSS-capitalized). */
const shownBillTo = async (q: Page) => norm(await BT(q).textContent().catch(() => ''));
const hasArrow = async (q: Page) => norm(await BT(q).innerText().catch(() => '')).includes('arrow_drop_down');
/** Pick `name` in the Bill To field and return AT ONCE — no wait for the save (the next click is "straight away"). */
async function pickNow(q: Page, name: string) {
  const f = BT(q); await f.click(); const inp = f.locator('input').first(); if (await inp.count()) await inp.fill(name);
  const opt = q.locator('.q-menu:visible .q-item').filter({ hasText: name }).first(); await opt.waitFor({ state: 'visible', timeout: 15_000 }); await opt.click();
}
/** "Add Deposit": the Finance tab button, or (v26.50.2+) the ⋮ menu item beside Customer PO. */
async function clickAddDeposit(q: Page) {
  const b = q.locator('button:visible', { hasText: /Add Deposit/i }).first(); if (await b.count()) { await b.click(); return 'button'; }
  const dots = q.locator('main i:visible, main button:visible').filter({ hasText: /^\s*more_vert\s*$/ });
  for (let i = 0; i < await dots.count(); i++) { await dots.nth(i).click().catch(() => {}); const it = q.locator('.q-menu:visible .q-item').filter({ hasText: /Add Deposit/i }).first();
    if (await it.waitFor({ state: 'visible', timeout: 1500 }).then(() => true, () => false)) { await it.click(); return 'menu'; } await q.keyboard.press('Escape'); }
  throw new Error('Add Deposit is not offered on the Finance tab (neither a button nor in the ⋮ menu)');
}
async function tab(q: Page, id: string, t: string) {
  await openCustomer(q, id); await q.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await q.waitForTimeout(4000);
  await expect(q.locator('.q-tab--active, [role=tab][aria-selected=true]').first(), `the ${t} tab is the one open`).toContainText(t);
}
/** Invoice rows for the work order on a customer account's unpaid list (read back through the app's own call; FACT only). */
async function invoiceRowsOn(s: any, acct: string | null | undefined, num: string): Promise<number | null> {
  if (!acct) return null; const r = await call(s, `/api/customer-account/list-unpaid-transaction?accountId=${acct}&openOnly=true`);
  const rows = r.j?.response?.collection || r.j?.data?.response?.collection || r.j?.data?.collection; return Array.isArray(rows) ? rows.filter((x: any) => JSON.stringify(x).includes(num)).length : null;
}
/** How often the work order's number appears in a customer's deposits (the app's /api/deposits?companyId=; FACT only). */
async function depositMentions(s: any, company: string, num: string) { const r = await call(s, `/api/deposits?companyId=${company}`); return { status: r.status, mentions: JSON.stringify(r.j).split(num).length - 1 }; }

// ======================================================================================================================================
// 10006545 runs at a location whose QuickBooks has a discount item (see TRAPS) — its own describe block, its own sign-in.
test.describe('25 · Quick clicks after a Bill To change — discount warning', () => {
  test.use({ workplace: process.env.BT_DISCOUNT_WORKPLACE || 'US Location' });

  test('10006545 · Changing the Bill To as the discount warning opens still creates the invoice @c10006545', async ({ s, page }) => {
    const C = '10006545'; const J = await seed(s, C, 'T1', { state: 'complete', discount: 150 });
    await openFinance(page, J.id); await expect(body(page)).toContainText(J.F); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 1);   // step 1: the Finance tab opens with Create Invoice
    await expandCard(page); expect(await shownBillTo(page)).toContain(J.P); await stepShot(page, 2);                                               // step 2: the Customer card shows Bill To = Payer
    await watchToasts(page); const tr = track(page);
    try {
      const created = page.waitForResponse((r) => r.url().includes('/api/invoices/create') && r.request().method() === 'POST', { timeout: 20_000 }).catch(() => null);
      const warn = page.locator('.q-dialog:visible').filter({ hasText: /Discount exceeds subtotal/i });
      await ciBtn(page).click(); fact(C, 'createInvoiceClickedMs', tr.ms()); await stepShot(page, 3);                                              // step 3: "Discount exceeds subtotal" opens
      // step 4 — straight away, while the warning opens, pick New Payer. Recorded as facts: could the list be opened, could the name be clicked.
      const p4: Record<string, unknown> = { warningAlreadyOpen: await warn.isVisible().catch(() => false), pickerHadArrow: await hasArrow(page) };
      try { await BT(page).click({ timeout: 4000 }); p4.fieldClickedMs = tr.ms(); } catch (e) { p4.fieldClick = String(e).split('\n')[0].slice(0, 160); }
      const inp = BT(page).locator('input').first(); if (await inp.count()) await inp.fill(J.NP, { timeout: 3000 }).catch((e) => { p4.typed = String(e).split('\n')[0].slice(0, 160); });
      const opt = page.locator('.q-menu:visible .q-item').filter({ hasText: J.NP }).first();
      p4.listOpened = await opt.waitFor({ state: 'visible', timeout: 5000 }).then(() => true, () => false);
      if (p4.listOpened) await opt.click({ timeout: 3000 }).then(() => { p4.pickedMs = tr.ms(); }, (e) => { p4.pickClick = String(e).split('\n')[0].slice(0, 160); });
      p4.billToSavesSent = tr.out.saves.length; p4.shownAfterPick = await shownBillTo(page); fact(C, 'step4', p4); await stepShot(page, 4);
      // step 5 — straight away, Continue on the warning (positive control: the warning must have opened, else the discount precondition is missing)
      const cont = warn.getByRole('button', { name: /^\s*Continue\s*$/ });
      const warned = await cont.waitFor({ state: 'visible', timeout: 30_000 }).then(() => true, () => false); fact(C, 'warningOpened', warned);
      expect(warned, 'precondition: the "Discount exceeds subtotal" warning opened (the $150 discount is on a $100 work order)').toBeTruthy();
      const saveRunning = tr.out.saves.some((x) => x.status === undefined);
      await cont.click({ timeout: 5000 }); fact(C, 'continueClicked', { ms: tr.ms(), billToSaveStillRunning: saveRunning }); await stepShot(page, 5);
      const res = await created; await page.waitForTimeout(3000);
      const msgs = billToMsgs(await toastLog(page)); const dialogs = (await page.locator('.q-dialog:visible').allInnerTexts().catch(() => [])).map((t) => norm(t).slice(0, 80));
      const w = await view(s, J.id); const invoiced = /invoiced/i.test(String(w.status)) || !!w.invoice_id; const picked = tr.out.saves.length > 0;
      fact(C, 'after', { createResponse: res ? res.status() : null, creates: tr.out.creates, saves: tr.out.saves, messages: msgs, dialogs, status: w.status, invoice_id: w.invoice_id ?? null, billTo: w.bill_to_company_name });
      // "never closes with no invoice and no message" — holds whatever happened at step 4
      if (!invoiced && !msgs.length) {
        const known = picked && !tr.out.creates.length && !dialogs.some((d) => /Discount exceeds subtotal/i.test(d));
        fact(C, 'outcome', known ? 'SV-14445 exactly: warning closed, no invoice, no message' : 'no invoice and no message, but not the SV-14445 shape');
        expect(false, known ? 'SV-14445 as expected: after Continue the window closed, no invoice was made and no message said why (TMS outcome 1: mark Failed, raise nothing new)'
          : `fails DIFFERENTLY from SV-14445 (TMS outcome 2: a new problem — report it): no invoice and no message; Bill To save sent=${picked}, invoice requests=${tr.out.creates.length}`).toBe(true);
      }
      if (!invoiced) {                                                                     // a message said why — the Expected's "or a message says why"
        if (!picked) { fact(C, 'outcome', 'NOT JUDGED: no Bill To change could be made at step 4; no invoice, a message showed'); test.skip(true, 'NOT JUDGED — step 4 could not be done (no Bill To change while the warning opened); no invoice and a message showed (see FACT 10006545 after). Judge by hand.'); }
        fact(C, 'outcome', 'no invoice, and a message said why — SV-14445 no longer happens as reported (TMS outcome 3: tell the QA lead)'); return;
      }
      await settleAfterCreateInvoice(page); const pr = await printPdf(page); const pdfBillTo = norm(blockOf(pr.items, 'b')); fact(C, 'pdfBillTo', pdfBillTo); await stepShot(page, 6);   // step 6: Print
      if (!picked) {
        fact(C, 'outcome', 'NOT JUDGED: the Bill To could not be changed while the warning opened (the app kept the picker shut / covered) — the invoice went to ' + w.bill_to_company_name);
        test.skip(true, 'NOT JUDGED — step 4 could not be done at normal speed: no Bill To change could be made while the warning opened (see FACT 10006545 step4). The invoice was made (no silent loss). Judge by hand.');
      }
      // Expected: "the invoice is created billed to New Payer … the PDF Bill To names New Payer"
      expect(w.bill_to_company_name, 'fails DIFFERENTLY from SV-14445 (TMS outcome 2): an invoice was made but the work order is not billed to New Payer').toBe(J.NP);
      expect(pdfBillTo, 'fails DIFFERENTLY from SV-14445 (TMS outcome 2): the PDF Bill To does not name New Payer').toContain(J.NP);
      fact(C, 'outcome', 'PASSED: invoice made, billed to New Payer — SV-14445 no longer happens (TMS outcome 3: tell the QA lead)');
    } finally { tr.stop(); }
  });
});

// ======================================================================================================================================
test.describe('25 · Quick clicks after a Bill To change', () => {

  test('10006546 · Create Invoice right after a Bill To change bills the payer the page shows @c10006546', async ({ s, page }) => {
    const C = '10006546'; const J = await seed(s, C, 'T2', { state: 'complete' });
    await openFinance(page, J.id); await expect(body(page)).toContainText(J.F); await expect(ciBtn(page)).toBeEnabled(); await stepShot(page, 1);   // step 1: the Finance tab opens with Create Invoice
    await expandCard(page); expect(await shownBillTo(page)).toContain(J.P);
    expect(await hasArrow(page), 'positive control for "read-only": the editable Bill To shows its drop-down arrow').toBeTruthy(); await stepShot(page, 2);   // step 2: Bill To = Payer
    await watchToasts(page); const tr = track(page);
    try {
      await pickNow(page, J.NP); fact(C, 'pick', { ms: tr.ms(), createInvoiceEnabledAtPick: await ciBtn(page).isEnabled().catch(() => null), savesSent: tr.out.saves.length }); await stepShot(page, 3);   // step 3: New Payer picked
      await clickCreateInvoice(page, ciBtn(page)); await stepShot(page, 4);                                                                         // step 4: straight away, Create Invoice
      const msgs = billToMsgs(await toastLog(page)); const shown = await shownBillTo(page);
      fact(C, 'afterCreate', { creates: tr.out.creates, saves: tr.out.saves, messages: msgs, shownBillTo: shown });
      await settleAfterCreateInvoice(page);
      const w = await view(s, J.id); fact(C, 'readBack', { status: w.status, invoice_id: w.invoice_id ?? null, billTo: w.bill_to_company_name });
      // Expected (step 4): "the invoice is created. If the Bill To change could not be saved, a message says why and the Bill To goes back to Payer —
      // it never stays on New Payer with no message"
      expect(String(w.status), 'the invoice is created').toMatch(/invoiced/i); expect(w.invoice_id, 'the invoice is created').toBeTruthy();
      const onNew = shown.includes(J.NP), onOld = !onNew && shown.includes(J.P);
      expect(onNew || onOld, `the card shows New Payer or Payer (it shows "${shown}")`).toBeTruthy();
      if (onOld) expect(msgs.length, 'the Bill To went back to Payer: a message says why').toBeGreaterThan(0);
      const want = onNew ? J.NP : J.P; expect(w.bill_to_company_name, 'the work order is billed to the Bill To the page shows').toBe(want);
      const pr = await printPdf(page); const pdfBillTo = norm(blockOf(pr.items, 'b')); fact(C, 'pdfBillTo', pdfBillTo); await stepShot(page, 5);   // step 5: Print
      expect(pdfBillTo, 'the PDF Bill To is the Bill To the page showed').toContain(want); if (want === J.NP) expect(pdfBillTo).not.toContain(J.P);
      await reloadPage(page); await page.waitForTimeout(3000); await stepShot(page, 6);                                                             // step 6: Reload
      await expect(body(page)).toContainText('Invoiced');                                                                                            // "the work order shows Invoiced"
      await expandCard(page); expect(await shownBillTo(page), "the card's Bill To is the invoice's Bill To").toContain(want);
      expect(await hasArrow(page), 'the Bill To is read-only (no drop-down arrow)').toBeFalsy(); await stepShot(page, 7);                               // step 7
    } finally { tr.stop(); }
  });

  test('10006547 · Add Deposit right after a Bill To change puts the deposit on the new payer @c10006547', async ({ s, page }) => {
    const C = '10006547'; const J = await seed(s, C, 'T3', { state: 'approved' });
    await openFinance(page, J.id); await expect(body(page)).toContainText(J.F); await stepShot(page, 1);                                           // step 1: the Finance tab opens
    await expandCard(page); expect(await shownBillTo(page)).toContain(J.P);
    expect(await hasArrow(page), 'positive control for "read-only": the editable Bill To shows its drop-down arrow').toBeTruthy(); await stepShot(page, 2);   // step 2: Bill To = Payer
    await watchToasts(page); const tr = track(page);
    try {
      await pickNow(page, J.NP); fact(C, 'pick', { ms: tr.ms(), savesSent: tr.out.saves.length }); await stepShot(page, 3);                       // step 3: New Payer picked
      const how = await clickAddDeposit(page); const d = dlg(page);                                                                                 // step 4: straight away, Add Deposit
      const opened = await d.filter({ hasText: /Create Deposit/i }).waitFor({ state: 'visible', timeout: 15_000 }).then(() => true, () => false);
      fact(C, 'createDepositWindow', { opened, via: how, ms: tr.ms(), saves: tr.out.saves, title: norm(await d.innerText().catch(() => '')).slice(0, 80) }); await stepShot(page, 4);
      expect(opened, 'the Create Deposit window opens').toBeTruthy();                                                                               // Expected: "Create Deposit opens"
      await d.locator('label').filter({ hasText: /Payment Method|Method/ }).first().click(); await page.waitForTimeout(1200);                      // step 5: any Payment Method
      await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click({ timeout: 3000 }).catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(800); await stepShot(page, 5);
      const amt = d.locator('label').filter({ hasText: /Amount/ }).first().locator('input'); await amt.fill('10.00'); await expect(amt).toHaveValue('10.00'); await stepShot(page, 6);   // step 6: 10.00
      await d.locator('button').filter({ hasText: /^\s*(Record Deposit|Save|Add Deposit)\s*$/ }).last().click(); await page.waitForTimeout(4000); await stepShot(page, 7);          // step 7: Record Deposit
      const msgs = billToMsgs(await toastLog(page)); const w = await view(s, J.id);
      fact(C, 'afterRecord', { messages: msgs, saves: tr.out.saves, billTo: w.bill_to_company_name, shownBillTo: await shownBillTo(page) });
      fact(C, 'depositsByApi', { newPayer: await depositMentions(s, J.np, J.number), payer: await depositMentions(s, J.p, J.number), workOrder: JSON.stringify((await call(s, `/api/work-orders/${J.id}/deposits`)).j).slice(0, 300) });
      // Expected (step 7): "the $10.00 deposit is listed; the Bill To shows New Payer and is read-only"
      await expect(page.locator('main')).toContainText('$10.00');
      expect(await shownBillTo(page), 'the Bill To shows New Payer').toContain(J.NP); expect(w.bill_to_company_name, 'the work order is billed to New Payer').toBe(J.NP);
      expect(await hasArrow(page), 'the Bill To is read-only (no drop-down arrow)').toBeFalsy();
      await tab(page, J.np, 'Deposits'); await expect(row(page, J.number).first(), "the deposit is on New Payer's Deposits tab").toContainText('$10.00'); await stepShot(page, 8);   // step 8
      await tab(page, J.p, 'Deposits'); await expect(page.locator('main'), "no deposit on Payer's Deposits tab").not.toContainText(J.number); await stepShot(page, 9);          // step 9 (the row locator found it on step 8 = positive control)
    } finally { tr.stop(); }
  });

  test('10006548 · Create Invoice right after picking a payer on Credit Hold is refused @c10006548', async ({ s, page }) => {
    const C = '10006548'; const J = await seed(s, C, 'T4', { state: 'complete', held: true });
    await openFinance(page, J.id); await expect(body(page)).toContainText(J.F); await expect(ciBtn(page)).toBeEnabled(); await expect(banner(page)).toHaveCount(0); await stepShot(page, 1);   // step 1
    await expandCard(page); expect(await shownBillTo(page)).toContain(J.P); await stepShot(page, 2);                                               // step 2: Bill To = Payer
    await watchToasts(page); const tr = track(page);
    try {
      await pickNow(page, J.HP); await stepShot(page, 3);                                                                                           // step 3: Held Payer picked
      const enabledAtClick = await ciBtn(page).isEnabled().catch(() => null);                                                                       // step 4: straight away, Create Invoice
      const clicked = await ciBtn(page).click({ timeout: 1500 }).then(() => true, (e) => String(e).split('\n')[0].slice(0, 160));
      fact(C, 'createInvoiceClick', { ms: tr.ms(), enabledAtClick, clicked, saves: tr.out.saves });
      const holdToast = page.locator('.q-notification:visible').filter({ hasText: HOLD(J.HP) }).first();
      const seen = await holdToast.waitFor({ state: 'visible', timeout: 10_000 }).then(() => true, () => false); await stepShot(page, 4);
      const btnOnToast = seen ? await holdToast.getByRole('button', { name: /Change Bill To/ }).isVisible().catch(() => false) : false;
      await page.waitForTimeout(4000);                                                                                                                // room for a second message to appear
      const all = await toastLog(page); const msgs = billToMsgs(all); const holds = msgs.filter((x) => x.t.includes(HOLD(J.HP)));
      fact(C, 'messages', { count: msgs.length, holdCount: holds.length, texts: msgs, changeBillToButton: btnOnToast, creates: tr.out.creates });
      // Expected (step 4): ONE error toast "Cannot invoice. The Bill To customer, <Held Payer>, is on Credit Hold" with a "Change Bill To" button;
      // no second toast; no invoice
      expect(seen, 'the Credit Hold message shows (positive control for "no second toast")').toBeTruthy(); expect(holds.length).toBeGreaterThanOrEqual(1);
      expect(btnOnToast, 'the message has a Change Bill To button').toBeTruthy();
      expect(holds.length, 'exactly one Credit Hold message').toBe(1); expect(msgs.length, `no second message (seen: ${msgs.map((x) => x.t).join(' | ')})`).toBe(1);
      expect((await view(s, J.id)).invoice_id ?? null, 'no invoice').toBeFalsy();
      await reloadPage(page); await page.waitForTimeout(5000); await stepShot(page, 5);                                                             // step 5: Reload
      const w = await view(s, J.id); fact(C, 'afterReload', { status: w.status, invoice_id: w.invoice_id ?? null, billTo: w.bill_to_company_name });
      // Expected (step 5): no invoice; the banner with that sentence shows; Create Invoice is disabled
      expect(w.invoice_id ?? null, 'no invoice after reload').toBeFalsy(); await expect(banner(page)).toHaveText(HOLD(J.HP)); await expect(ciBtn(page)).toBeDisabled();
    } finally { tr.stop(); }
  });

  test('10006549 · Double-clicking Create Invoice after a Bill To change makes one invoice @c10006549', async ({ s, page }) => {
    const C = '10006549'; const J = await seed(s, C, 'T5', { state: 'complete' }); const payerAcct = (await view(s, J.id)).customer_account_id;
    await openFinance(page, J.id); await expect(body(page)).toContainText(J.F); await expect(ciBtn(page)).toBeEnabled(); await stepShot(page, 1);   // step 1
    await expandCard(page); expect(await shownBillTo(page)).toContain(J.P); await stepShot(page, 2);                                               // step 2: Bill To = Payer
    await watchToasts(page); const tr = track(page);
    try {
      await pickNow(page, J.NP); fact(C, 'pick', { ms: tr.ms(), savesSent: tr.out.saves.length }); await stepShot(page, 3);                       // step 3: New Payer picked
      const first = page.waitForResponse((r) => r.url().includes('/api/invoices/create') && r.request().method() === 'POST', { timeout: 60_000 }).catch(() => null);
      await ciBtn(page).dblclick(); fact(C, 'doubleClickMs', tr.ms());                                                                              // step 4: straight away, double-click
      await first; await page.waitForTimeout(6000); await stepShot(page, 4);                                                                        // room for a second invoice request
      const msgs = billToMsgs(await toastLog(page));
      const ids = [...new Set(tr.out.creates.map((x) => x.invoice_id).filter(Boolean))];
      fact(C, 'creates', { requests: tr.out.creates, distinctInvoiceIds: ids, saves: tr.out.saves, messages: msgs });
      await settleAfterCreateInvoice(page);
      const w = await view(s, J.id);
      fact(C, 'invoiceRowsByApi', { newPayerAccount: await invoiceRowsOn(s, w.customer_account_id, J.number), payerAccount: await invoiceRowsOn(s, payerAcct, J.number), sameAccount: w.customer_account_id === payerAcct });
      fact(C, 'readBack', { status: w.status, invoice_id: w.invoice_id ?? null, billTo: w.bill_to_company_name });
      // Expected (step 4): "one invoice is created for the work order"
      expect(String(w.status), 'the work order is invoiced').toMatch(/invoiced/i); expect(ids.length, 'the double-click made at most one invoice').toBeLessThanOrEqual(1);
      expect(w.bill_to_company_name).toBe(J.NP);
      await tab(page, J.np, 'Invoices'); await expect(row(page, J.number), "the invoice is listed ONCE on New Payer's Invoices tab").toHaveCount(1); await stepShot(page, 5);   // step 5
      await tab(page, J.p, 'Invoices'); await expect(row(page, J.number), "no invoice on Payer's Invoices tab (the same row locator found it on step 5)").toHaveCount(0); await stepShot(page, 6);   // step 6
    } finally { tr.stop(); }
  });
});

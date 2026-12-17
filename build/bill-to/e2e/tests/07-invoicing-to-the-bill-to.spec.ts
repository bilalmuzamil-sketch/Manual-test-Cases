// 07 · Invoicing to the Bill To — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–12 Dec 2026, run62/s07a–s07h.mjs, seed07.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 7 — messages quoted
// verbatim from the manual cases (HOLD, SELF_HOLD below).
// Not automated here (see README): 10000959 (needs an invoice made BEFORE the Bill To release — data the product can no longer create);
// 10005326 (Skipped in the run); 10005914 (Move Customers from a Credit Terms page row — still to write); 10006523 (pricing tier — still to write).
// TRAPS encoded below:
//  - "Create Invoice" is DISABLED (not refused) while Customer PO is empty and the payer requires one; its tooltip says why.
//  - Create Invoice pops a "New Customer Payment" window; it is closed before printing.
//  - The Credit Terms drop-down in Edit Customer is a VIRTUAL list (wheel over the menu until the option appears — chooseTerm()).
//  - The legacy/modern document design is an organisation setting (invoice-settings/change-design); the legacy test switches it and ALWAYS
//    switches back, reading the setting back.
//  - Amounts owed are made exact with a tax-Exempt customer, no shop supplies and one Fixed Line Total line (owe()).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, contact, asset, workOrder, partSale, billTo, approve, makeComplete, invoiceWO, fixedLine, completeLines, invoiceExact, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { settleAfterCreateInvoice, openCustomer, openJob, dlg, menuItems, woBillTo, pick, norm, saveCustomerWindow , hideAccountingHub, stopAutoNewLine } from '../fixtures/ui.js';
import { openFinance, printPdf, blockOf } from '../fixtures/pdf.js';
import { asUser, go } from '../fixtures/roles.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const HOLD = (payer: string) => `Cannot invoice. The Bill To customer, ${payer}, is on Credit Hold`;
const SELF_HOLD = 'This customer is on Credit Hold!';
const BT = woBillTo;
const body = (q: Page) => q.locator('body');
const head = (q: Page) => q.locator('main .q-card').first();
// 15 Dec 2026 (v26.50.x): the Credit Hold / Over limit badges are role="status" elements beside the work order number (not .q-badge/.q-chip)
// 15 Dec 2026 (v26.50.2): the Credit Hold / Over Limit badges arrive a few seconds AFTER the page (they load with the payer) — wait up to 12 s for one
// before reading, so an early read does not miss them; a check that expects NO badge simply pays the 12 s.
const badges = async (q: Page) => {
  // 16 Dec 2026: read every visible status pill in the page body. Only the work order / part sale header ever carries "Credit Hold" or "Over limit"
  // (the line pills say Complete, Approved, AI …), so the whole body is safe for both "shows" and "does not show" checks — the earlier
  // heading-relative read picked the wrong heading on v26.50.2.
  // 16 Dec 2026: the left-hand card (number + pills) is NOT inside the <main> tag (aria shows role=main on another element), so read the whole page.
  // The header pill's NAME can live in aria-label/title with little or no visible text (aria snapshot "status \"Credit Hold\"", innerText missing it),
  // so each pill is read as innerText + aria-label + title, and the wait polls that same reading.
  const read = async () => (await q.locator('[role=status], .q-badge').evaluateAll((es) => es.filter((e) => (e as HTMLElement).offsetParent !== null || getComputedStyle(e).position === 'fixed')
    .map((e) => [(e as HTMLElement).innerText, e.getAttribute('aria-label'), e.getAttribute('title')].filter(Boolean).join(' ')))).map(norm);
  for (let i = 0; i < 12; i++) { const r = await read(); if (r.some((t) => /credit hold|over limit/i.test(t))) return r; await q.waitForTimeout(1000); }
  return read(); };
/** 16 Dec 2026 (v26.50.2): "Add Deposit" may sit in the Finance tab's ⋮ menu beside Customer PO instead of as a button — true when it is offered either way. */
async function depositOffered(q: Page) { if (await q.locator('button:visible', { hasText: /Add Deposit/i }).count()) return true;
  const dots = q.locator('main i:visible, main button:visible').filter({ hasText: /^\s*more_vert\s*$/ }); for (let i = 0; i < await dots.count(); i++) { await dots.nth(i).click().catch(() => {}); await q.waitForTimeout(1200);
    const it = q.locator('.q-menu:visible .q-item').filter({ hasText: /Add Deposit/i }); const n = await it.count(); const all = await q.locator('.q-menu:visible .q-item').allInnerTexts().catch(() => []); await q.keyboard.press('Escape'); await q.waitForTimeout(600);
    console.log('menu', i, JSON.stringify(all)); if (n) return true; } return false; }
const banner = (q: Page) => q.locator('main').getByText(/Cannot invoice\. The Bill To customer|This customer is on Credit Hold!/).first();
const ciBtn = (q: Page) => q.locator('button:visible', { hasText: 'Create Invoice' }).first();
const cbt = (q: Page) => q.locator('button:visible', { hasText: 'Change Bill To' }).first();
const esc = (t: string) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
async function fin(q: Page) { await q.getByRole('tab', { name: /^\s*Finance/ }).first().click();   /* role=tab: the part sale page's tabs are not .q-tab:visible on v26.50.2 */ await q.waitForTimeout(5000); }
async function hoverTip(q: Page, loc: ReturnType<Page['locator']>) { const bb = (await loc.boundingBox())!; await q.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await q.waitForTimeout(2500); return norm((await q.locator('.q-tooltip:visible').allInnerTexts()).join(' | ')); }
const closeDialogs = (q: Page) => settleAfterCreateInvoice(q);
async function createInvoice(q: Page) { await ciBtn(q).click(); await q.waitForTimeout(6000); await closeDialogs(q); }
/** Credit Terms in Edit Customer: a virtual list — wheel over the open menu until the option appears. */
async function chooseTerm(q: Page, d: ReturnType<typeof dlg>, name: string) {
  const f = d.locator('.q-field:has(.q-field__label:text-is("Credit Terms"))').first(); await f.click(); await q.waitForTimeout(1200);
  const wheel = async (dy: number) => { const b = await q.locator('.q-menu:visible').last().boundingBox(); if (!b) return; await q.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await q.mouse.wheel(0, dy); await q.waitForTimeout(300); };
  for (let i = 0; i < 30; i++) { const it = await menuItems(q); if (it[0] && /^COD/.test(it[0])) break; await wheel(-1800); }
  const re = new RegExp('^\\s*(check\\s*)?' + esc(name).replace(/ /g, '\\s*') + '(\\s*Default)?\\s*$');
  for (let i = 0; i < 80; i++) { const it = q.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); if (await it.count()) { await it.click(); await q.waitForTimeout(900); await expect(f).toContainText(name); return; } await wheel(150); }
  throw new Error('Credit Terms has no option ' + name);
}
async function editCustomer(q: Page, id: string) { await openCustomer(q, id); await q.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await q.waitForTimeout(3000); const d = dlg(q); await expect(d).toContainText('Edit Customer'); return d; }
// 15 Dec 2026: the window's Save can need a second press after the last field loses focus (fixtures/ui.ts saveCustomerWindow, as tests/08 and 10 use)
async function saveDialog(q: Page, d: ReturnType<typeof dlg>) { void d; await saveCustomerWindow(q); await expect(q.locator('.q-dialog:visible')).toHaveCount(0); }
const NET = { credit_term: 'Net 30' }, HOLDT = { credit_term: 'Credit Hold' };
/** A customer with settings; exempt = tax Exempt + no shop supplies (for exact amounts). */
async function cust(s: any, name: string, extra: Record<string, unknown> = {}, o: { exempt?: boolean; payer?: string } = {}) {
  const ex = { ...(o.exempt ? { shop_supplies_charge: 0 } : {}), ...extra }; const id = await customer(s, name, null, ex);
  if (o.exempt || o.payer || Object.keys(extra).length) await setCustomer(s, id, name, { ...ex, ...(o.payer ? { default_bill_to_company_id: o.payer } : {}) }, o.exempt ? EXEMPT : null);
  return id;
}
/** The customer owes exactly `amt` on one unpaid invoice of its own. */
async function owe(s: any, cid: string, amt: string) { const w = await workOrder(s, cid, 'Owed ' + amt); await fixedLine(s, w.id, amt); await completeLines(s, w.id); await invoiceExact(s, w.id, amt); }
async function job(s: any, cid: string, o: { ps?: boolean; payer?: string; state?: 'approved' | 'complete' | 'invoiced'; fixed?: string } = {}) {
  const id = o.ps ? (await partSale(s, cid)).id : (await workOrder(s, cid, 'BT-S7 Unit')).id; if (o.payer) await billTo(s, id, o.payer); if (o.fixed) await fixedLine(s, id, o.fixed);
  if (o.state === 'approved') { if (o.fixed) await call(s, '/api/work-orders/change-status', { id, status: 'approved' }); else await approve(s, id); }
  if (o.state === 'complete' || o.state === 'invoiced') { if (o.fixed) await completeLines(s, id); else await makeComplete(s, id); }
  if (o.state === 'invoiced') await invoiceWO(s, id); return id;
}
const pdfDates = (t: string) => { const m = t.match(/Invoice date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4}).*?Due date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4})/); return m ? [new Date(m[1] + ' 12:00 UTC'), new Date(m[2] + ' 12:00 UTC')] : null; };

test.describe('07 · Invoicing to the Bill To', () => {

  test('10000729 · A new invoice prints the payer details and the due date from its credit term @c10000729', async ({ s, page }) => {
    const B = nm('BT-S7-1 Branch'), P = nm('BT-S7-1 Payer'); const b = await cust(s, B, { address_1: 'BT-S7-1 Branch Road', telephone: '555-0111' }); const p = await cust(s, P, { ...NET, address_1: 'BT-S7-1 Payer Road', telephone: '555-0121' });
    const id = await job(s, b, { payer: p, state: 'complete' });
    await openJob(page, id); await expect(body(page)).toContainText(B); await stepShot(page, 1);                                                                     // step 1
    await fin(page); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 2);                                                                                 // step 2
    await createInvoice(page); expect((await view(s, id)).status).toMatch(/invoiced/i); await stepShot(page, 3);                                                      // step 3
    const pr = await printPdf(page); const t = norm(pr.text); const bt = norm(blockOf(pr.items, 'b')); await stepShot(page, 4);                                        // step 4
    // the case speaks of the "Bill To" block only: since v26.50 the invoice also prints a separate Customer block with the branch (Story 8), so the
    // branch's address may appear elsewhere on the page — it must not be IN the Bill To block
    expect(bt).toContain(P); expect(bt).toContain('BT-S7-1 Payer Road'); expect(bt).toMatch(/555.?0121/); expect(bt).not.toContain('BT-S7-1 Branch Road'); expect(bt).not.toMatch(/555.?0111/);
    const d = pdfDates(t); expect(d, 'invoice and due dates printed').toBeTruthy();
    expect(Math.abs(d![0].getTime() - Date.now()) / 864e5, 'dated today').toBeLessThan(1.5);
    expect(Math.round((d![1].getTime() - d![0].getTime()) / 864e5), 'due N = 30 days after the invoice date (the payer\'s Net 30)').toBe(30);
  });

  test('10000730 · Later changes to the payer do not change an existing invoice @c10000730', async ({ s, page }) => {
    const B = nm('BT-S7-2 Branch'), P = nm('BT-S7-2 Payer'); const b = await cust(s, B); const p = await cust(s, P, { ...NET, address_1: 'BT-S7-2 Payer Road', telephone: '555-0122' });
    const id = await job(s, b, { payer: p, state: 'invoiced' });
    await openFinance(page, id); const before = norm((await printPdf(page)).text); const d0 = pdfDates(before)!;                             // the "screenshot" before step 1
    const d = await editCustomer(page, p); await stepShot(page, 1);                                                                                                    // steps 1–2
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(`${P} Renamed`); await stepShot(page, 3);                                           // step 3
    await d.locator('label').filter({ hasText: /^\s*Address 1/ }).locator('input').fill('BT-S7-2 New Street'); await stepShot(page, 4);                                // step 4
    await d.locator('label').filter({ hasText: /^\s*Phone/ }).locator('input').fill('555-0172'); await stepShot(page, 5);                                              // step 5
    await chooseTerm(page, d, 'Net 15'); await stepShot(page, 6);                                                                                                      // step 6 (M = 15, as the hand run)
    await saveDialog(page, d); await expect(page.locator('main')).toContainText(`${P} Renamed`); await stepShot(page, 7);                                             // step 7
    await openFinance(page, id); await expect(body(page)).toContainText(/Invoice/); await stepShot(page, 8);                                                          // steps 8–9
    const t = norm((await printPdf(page)).text); await stepShot(page, 10);                                                                                              // step 10
    expect(t).toContain(P); expect(t).not.toContain(`${P} Renamed`); expect(t).toContain('BT-S7-2 Payer Road'); expect(t).not.toContain('BT-S7-2 New Street'); expect(t).toMatch(/555.?0122/); expect(t).not.toMatch(/555.?0172/);
    const d1 = pdfDates(t)!; expect(d1[1].getTime(), 'due date unchanged').toBe(d0[1].getTime());
  });

  test('10000732 · Changing the Bill To does not change the work order total @c10000732', async ({ s, page }) => {
    const B = nm('BT-S7-5 Branch'), P = nm('BT-S7-5 Payer'); const b = await cust(s, B, { shop_supplies_charge: 0 }); await cust(s, P, {}, { exempt: true });
    const W = await workOrder(s, b, 'S7-5 Unit');
    await call(s, '/api/work-orders/lines/create', { work_order_id: W.id, line_name: 'ZZAUTOTEST part 100', description: 'ZZAUTOTEST part 100', time_estimate: '0', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: false, is_warranty: false, tech_story: '', fixed_line_total: '100.00', fixed_line_labor_price: '0', fixed_line_parts_price: '100.00', assigned_techs: [], another: false });
    await call(s, '/api/work-orders/change-status', { id: W.id, status: 'approved' });
    await openJob(page, W.id); await expect(body(page)).toContainText(B); await stepShot(page, 1);                                                                   // step 1
    await fin(page); const t0 = norm(await page.locator('main').innerText()); expect(t0).toContain('$100.00'); expect(t0).toContain('$5.00'); expect(t0).toContain('$105.00'); await stepShot(page, 2);   // step 2
    await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 3);                                                                                   // step 3
    await BT(page).click(); await page.waitForTimeout(1500); await BT(page).locator('input').fill(P); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: P }).first().click(); await page.waitForTimeout(2500);
    await expect(BT(page)).toContainText(P); await stepShot(page, 4);                                                                                                  // step 4
    await fin(page); const t1 = norm(await page.locator('main').innerText()); expect(t1).toContain('$100.00'); expect(t1).toContain('$5.00'); expect(t1).toContain('$105.00'); await stepShot(page, 5);   // step 5: tax follows the branch
  });

  test('10000733 · The payer PO is required setting refuses an invoice with an empty Customer PO @c10000733', async ({ s, page }) => {
    const B = nm('BT-S7-6 Branch'), P = nm('BT-S7-6 Payer'); const b = await cust(s, B); const p = await cust(s, P, { require_po: true }); const id = await job(s, b, { payer: p, state: 'complete' });
    await openJob(page, id); await expect(body(page)).toContainText(B); await stepShot(page, 1);                                                                     // step 1
    await fin(page); const po = page.locator('label').filter({ hasText: /Customer PO/ }).locator('input').first(); await expect(po).toHaveValue(''); await stepShot(page, 2);   // step 2
    await expect(ciBtn(page), 'refused: Create Invoice is disabled while Customer PO is empty').toBeDisabled(); await stepShot(page, 3);                               // step 3
    expect(await hoverTip(page, ciBtn(page))).toContain('Customer PO is required'); expect((await view(s, id)).invoice_id ?? null).toBeFalsy();
    await po.fill('BT-S7-6 PO 1001'); await po.press('Tab'); await page.waitForTimeout(2500); await expect(po).toHaveValue('BT-S7-6 PO 1001'); await stepShot(page, 4);   // step 4
    await createInvoice(page); expect((await view(s, id)).status).toMatch(/invoiced/i); await stepShot(page, 5);                                                      // step 5
  });

  test('10000734 · The customer own PO is required setting does not apply when someone else pays @c10000734', async ({ s, page }) => {
    const B = nm('BT-S7-7 Branch'), P = nm('BT-S7-7 Payer'); const b = await cust(s, B, { require_po: true }); const p = await cust(s, P);
    const w1 = await job(s, b, { payer: p, state: 'complete' }); const w2 = await job(s, b, { state: 'complete' });
    await openJob(page, w2); await expect(body(page)).toContainText(B); await stepShot(page, 1);                                                                     // step 1
    await fin(page); await expect(page.locator('label').filter({ hasText: /Customer PO/ }).locator('input').first()).toHaveValue(''); await stepShot(page, 2);        // step 2
    await expect(ciBtn(page)).toBeDisabled(); expect(await hoverTip(page, ciBtn(page))).toContain('Customer PO is required'); await stepShot(page, 3);                 // step 3
    await openJob(page, w1); await expect(body(page)).toContainText(B); await stepShot(page, 4);                                                                     // step 4
    await fin(page); await expect(page.locator('label').filter({ hasText: /Customer PO/ }).locator('input').first()).toHaveValue(''); await stepShot(page, 5);        // step 5
    await createInvoice(page); expect((await view(s, w1)).status).toMatch(/invoiced/i); await stepShot(page, 6);                                                      // step 6
  });

  test('10000735 · The Over Limit badge measures the payer, and invoicing adds no warning @c10000735', async ({ s, page }) => {
    const B = nm('BT-S7-8 Branch'), P = nm('BT-S7-8 Payer'); const b = await cust(s, B, {}, { exempt: true }); const p = await cust(s, P, { ...NET, credit_limit: 500 }, { exempt: true }); await owe(s, p, '600.00');
    const w1 = await job(s, b, { payer: p, state: 'complete', fixed: '150.00' }); const w2 = await job(s, b, { state: 'approved' });
    await openJob(page, w2); expect((await badges(page)).join(' '), 'no Over Limit badge').not.toMatch(/over limit/i); await stepShot(page, 1);                       // step 1
    await openJob(page, w1); expect((await badges(page)).join(' '), 'Over Limit badge (the payer is over)').toMatch(/over limit/i); await stepShot(page, 2);           // step 2
    await fin(page); await expect(ciBtn(page)).toBeEnabled(); await stepShot(page, 3);                                                                                 // step 3
    await ciBtn(page).click(); await page.waitForTimeout(6000); await stepShot(page, 4);                                                                               // step 4
    expect(norm((await page.locator('.q-notification:visible, .q-dialog:visible').allInnerTexts()).join(' ')), 'no over-limit warning on the way').not.toMatch(/limit/i);
    await closeDialogs(page); expect((await view(s, w1)).status).toMatch(/invoiced/i);
  });

  test('10000736 · An over-limit customer shows no Over Limit badge when its payer is under limit @c10000736', async ({ s, page }) => {
    const B = nm('BT-S7-9 Branch'), P = nm('BT-S7-9 Payer'); const b = await cust(s, B, { ...NET, credit_limit: 100 }, { exempt: true }); await owe(s, b, '400.00');
    const p = await cust(s, P, { ...NET, credit_limit: 500 }, { exempt: true }); await owe(s, p, '100.00');
    const w1 = await workOrder(s, b, 'S7-9-1 Unit'); await billTo(s, w1.id, p); await call(s, '/api/work-orders/change-status', { id: w1.id, status: 'approved' });
    const w2 = await job(s, b, { state: 'approved' });
    await openJob(page, w2); expect((await badges(page)).join(' '), 'Over Limit (the branch itself is over)').toMatch(/over limit/i); await stepShot(page, 1);        // step 1
    await openJob(page, w1.id); expect((await badges(page)).join(' '), 'no Over Limit (the payer is under)').not.toMatch(/over limit/i); await stepShot(page, 2);     // step 2
  });

  test('10000737 · Payer on Credit Hold: banner, Credit Hold badge and a disabled Create Invoice @c10000737', async ({ s, page }) => {
    const B = nm('BT-S7-12 Branch'), P = nm('BT-S7-12 Payer'); const b = await cust(s, B); const p = await cust(s, P, HOLDT); const id = await job(s, b, { payer: p, state: 'complete' });
    await openJob(page, id); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 1);                         // step 1
    expect((await badges(page)).join(' ')).toMatch(/credit hold/i);
    await fin(page); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 2);                                 // step 2
    await expect(page.getByRole('textbox', { name: /Customer PO/ }).first()).toBeVisible(); /* case v11 (QA lead 16 Dec 2026): Add Deposit is not expected on a Complete work order — ShopView offers it only while open */ await expect(ciBtn(page)).toBeDisabled();
    expect(await hoverTip(page, ciBtn(page))).toContain(HOLD(P)); await stepShot(page, 3);                                                                             // step 3
  });

  test('10000738 · Part sale with a payer on Credit Hold shows the banner and blocks Create Invoice @c10000738', async ({ s, page }) => {
    const B = nm('BT-S7-15 Branch'), P = nm('BT-S7-15 Payer'); const b = await cust(s, B); const p = await cust(s, P, HOLDT); const id = await job(s, b, { ps: true, payer: p, state: 'complete' });
    await openJob(page, id, true); await expect(body(page)).toContainText(B); await stepShot(page, 1);                                                               // step 1
    await fin(page); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 2);                                 // step 2
    await expect(ciBtn(page)).toBeDisabled(); expect(await hoverTip(page, ciBtn(page))).toContain(HOLD(P)); await stepShot(page, 3);                                  // step 3
    await cbt(page).click(); await page.waitForTimeout(2500); await stepShot(page, 4);                                                                                 // step 4
    expect((await menuItems(page))[0]).toBe(`${B} (this customer)`); expect(await BT(page).locator('input').evaluate((e) => e === document.activeElement)).toBeTruthy();
  });

  test('10000739 · Change Bill To opens the Bill To list, and picking the customer clears the hold @c10000739', async ({ s, page }) => {
    const B = nm('BT-S7-13 Branch'), P = nm('BT-S7-13 Payer'); const b = await cust(s, B); const p = await cust(s, P, HOLDT); const id = await job(s, b, { payer: p, state: 'complete' });
    await openJob(page, id); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 1);                         // step 1
    await cbt(page).click(); await page.waitForTimeout(2500); await stepShot(page, 2);                                                                                 // step 2
    const l = await menuItems(page); expect(l[0]).toBe(`${B} (this customer)`); await expect(BT(page)).toBeInViewport();
    expect(await page.locator('.q-menu:visible .q-item--active, .q-menu:visible [aria-selected=true]').allInnerTexts().then((x) => x.map(norm))).toContain(P);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: `${B} (this customer)` }).first().click(); await page.waitForTimeout(3000); await stepShot(page, 3);   // step 3
    await expect(BT(page)).toContainText(/This customer/i); await expect(banner(page)).toHaveCount(0); expect((await badges(page)).join(' ')).not.toMatch(/credit hold/i);
    await fin(page); await expect(ciBtn(page)).toBeEnabled(); await stepShot(page, 4);                                                                                 // step 4
  });

  test('10000740 · On a phone, Change Bill To opens the Details at the Bill To list @c10000740', async ({ s, page }) => {
    const B = nm('BT-S7-14 Branch'), P = nm('BT-S7-14 Payer'); const b = await cust(s, B); const p = await cust(s, P, HOLDT); const id = await job(s, b, { payer: p, state: 'complete' });
    await page.setViewportSize({ width: 390, height: 844 });
    try {
      await openJob(page, id); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 1);                       // step 1
      expect(norm(await page.locator('body').innerText())).toMatch(/Credit Hold/);
      await cbt(page).tap().catch(async () => cbt(page).click()); await page.waitForTimeout(2500); await stepShot(page, 2);                                            // step 2
      const l = await menuItems(page); expect(l[0]).toBe(`${B} (this customer)`);
      await page.keyboard.press('Escape'); await page.waitForTimeout(800); await expect(BT(page)).toContainText(P); await stepShot(page, 3);                          // step 3
    } finally { await page.setViewportSize({ width: 1440, height: 900 }); }
  });

  test('10000742 · Create Invoice on a page opened before the payer Credit Hold is refused @c10000742', async ({ s, page }) => {
    const B = nm('BT-S7-16 Branch'), P = nm('BT-S7-16 Payer'); const b = await cust(s, B); const p = await cust(s, P); const id = await job(s, b, { payer: p, state: 'complete' });
    await openFinance(page, id); const p2 = await page.context().newPage();
    const d = await editCustomer(p2, p); await stepShot(p2, 1);                                                                                                      // step 1
    await chooseTerm(p2, d, 'Credit Hold'); await stepShot(p2, 2);                                                                                                   // step 2
    await saveDialog(p2, d); await stepShot(p2, 3);                                                                                                                  // step 3
    await page.bringToFront(); await expect(ciBtn(page)).toBeEnabled(); await expect(banner(page)).toHaveCount(0); await stepShot(page, 4);                            // step 4
    await ciBtn(page).click(); await page.waitForTimeout(3000); await stepShot(page, 5);                                                                               // step 5
    const toasts = page.locator('.q-notification:visible').filter({ hasText: HOLD(P) }); await expect(toasts).toHaveCount(1); await expect(toasts.first().getByRole('button', { name: /Change Bill To/ })).toBeVisible();
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await stepShot(page, 6);                                                                                     // step 6
    expect((await view(s, id)).invoice_id ?? null, 'no invoice').toBeFalsy(); await expect(banner(page)).toHaveText(HOLD(P)); await expect(ciBtn(page)).toBeDisabled();
    await p2.close();
  });

  test('10000745 · The customer own Credit Hold does not block an invoice billed to someone else @c10000745', async ({ s, page }) => {
    const B = nm('BT-S7-17 Branch'), P = nm('BT-S7-17 Payer'); const b = await cust(s, B, HOLDT); const p = await cust(s, P);
    const w1 = await job(s, b, { payer: p, state: 'complete' }); const w2 = await job(s, b, { state: 'complete' });
    await openJob(page, w2); await expect(banner(page)).toHaveText(SELF_HOLD); await stepShot(page, 1);                                                               // step 1
    await openJob(page, w1); await expect(banner(page)).toHaveCount(0); await stepShot(page, 2);                                                                      // step 2
    await fin(page); await expect(ciBtn(page)).toBeEnabled(); await stepShot(page, 3);                                                                                 // step 3
    await createInvoice(page); expect((await view(s, w1)).status).toMatch(/invoiced/i); await stepShot(page, 4);                                                      // step 4
    expect(norm((await printPdf(page)).text)).toMatch(new RegExp('BILL TO.*' + esc(P))); await stepShot(page, 5);                                                     // step 5
  });

  test('10000746 · A self-billed customer on Credit Hold keeps its own Credit Hold messages @c10000746', async ({ s, page }) => {
    const S = nm('BT-S7-18 Solo'); const so = await cust(s, S, HOLDT); const id = await job(s, so, { state: 'complete' });
    await openJob(page, id); await expect(banner(page)).toHaveText(SELF_HOLD); await expect(cbt(page)).toHaveCount(0); await stepShot(page, 1);                        // step 1
    await fin(page); expect((await view(s, id)).invoice_id ?? null).toBeFalsy(); await stepShot(page, 2);                                                              // step 2
    if (await ciBtn(page).isEnabled()) { await ciBtn(page).click(); await page.waitForTimeout(3000); await expect(page.locator('.q-notification:visible').filter({ hasText: 'Cannot invoice this customer. Customer is on Credit Hold' })).toHaveCount(1); }
    else expect(await hoverTip(page, ciBtn(page))).toContain('Cannot invoice this customer. Customer is on Credit Hold'); await stepShot(page, 3);                      // step 3
    expect((await view(s, id)).invoice_id ?? null).toBeFalsy();
  });

  test('10000747 · Without Work orders Create & Edit the payer hold banner has no Change Bill To @c10000747', async ({ s }) => {
    const B = nm('BT-S7-20 Branch'), P = nm('BT-S7-20 Payer'); const b = await cust(s, B); const p = await cust(s, P, HOLDT); const id = await job(s, b, { payer: p, state: 'complete' });
    await asUser(s, 'nojobedit', async (q) => {
      await go(q, `/workorders/${id}`); await expect(banner(q)).toHaveText(HOLD(P)); await expect(cbt(q)).toHaveCount(0);                    // step 1
      const card = q.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]'); expect(norm(await card.innerText())).toContain(`Bill To ${P}`);
      expect(norm(await card.innerText())).not.toMatch(/Bill To[^]*?arrow_drop_down/);
    });
  });

  test('10000748 · Once invoiced, a payer on Credit Hold shows no Credit Hold banner @c10000748', async ({ s, page }) => {
    const B = nm('BT-S7-19 Branch'), P = nm('BT-S7-19 Payer'); const b = await cust(s, B); const p = await cust(s, P);
    const w1 = await job(s, b, { payer: p, state: 'invoiced' }); const w3 = await job(s, b, { payer: p, state: 'complete' });
    const d = await editCustomer(page, p); await chooseTerm(page, d, 'Credit Hold'); await saveDialog(page, d); await stepShot(page, 1);                                // steps 1–4
    await openJob(page, w3); await expect(banner(page)).toHaveText(HOLD(P)); await stepShot(page, 5);                                                                 // step 5 (control: the hold took effect)
    await openJob(page, w1); await expect(body(page)).toContainText('Invoiced'); await expect(banner(page)).toHaveCount(0); await stepShot(page, 6);                  // step 6
  });

  test('10000752 · A self-billed invoice keeps the phone it was created with @c10000752', async ({ s, page }) => {
    const S = nm('BT-S7-3 Solo'); const so = await cust(s, S, { telephone: '555-0131' }); const id = await job(s, so, { state: 'complete' });
    await openJob(page, id); await expect(body(page)).toContainText(S); await stepShot(page, 1);                                                                     // step 1
    await fin(page); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 2);                                                                                 // step 2
    await createInvoice(page); expect((await view(s, id)).status).toMatch(/invoiced/i); await stepShot(page, 3);                                                      // step 3
    let t = norm((await printPdf(page)).text); expect(t).toMatch(new RegExp('BILL TO.*' + esc(S))); expect(t).toMatch(/555.?0131/); await stepShot(page, 4);          // step 4
    const d = await editCustomer(page, so); await expect(page.locator('main')).toContainText(/555.?0131/); await stepShot(page, 5);                                   // steps 5–6
    await d.locator('label').filter({ hasText: /^\s*Phone/ }).locator('input').fill('555-0132'); await saveDialog(page, d); await stepShot(page, 7);                   // steps 7–8
    await expect(page.locator('main')).toContainText(/555\D{0,4}013\D{0,4}2/)   /* shown as "(555) 013 - 2" on v26.50.2 */;
    await openFinance(page, id); t = norm((await printPdf(page)).text); await stepShot(page, 9);                                                                       // steps 9–11
    expect(t).toMatch(/555.?0131/); expect(t).not.toMatch(/555.?0132/);
  });

  test('10000751 · The modern invoice Bill To block prints the payer name, address and phone @c10000751', async ({ s, page }) => {
    const B = nm('BT-S7-4 Branch'), P = nm('BT-S7-4 Payer'); const b = await cust(s, B, { address_1: 'BT-S7-4 Branch Road', telephone: '555-0141' }); const p = await cust(s, P, { address_1: 'BT-S7-4 Payer Road', telephone: '555-0142' });
    const id = await job(s, b, { payer: p, state: 'complete' });
    expect((await call(s, '/api/organizations/invoice-settings/view')).j?.data?.documentDesign, 'precondition: modern design').toBe('modern');
    await openJob(page, id); await expect(body(page)).toContainText(B); await fin(page); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 1);             // steps 1–2
    await createInvoice(page); expect((await view(s, id)).status).toMatch(/invoiced/i); await stepShot(page, 3);                                                      // step 3
    const pr = await printPdf(page); const bt = norm(blockOf(pr.items, 'b')); await stepShot(page, 4);                                                                // step 4: the Bill To block only (Customer block prints the branch, Story 8)
    expect(bt).toContain(P); expect(bt).toContain('BT-S7-4 Payer Road'); expect(bt).toMatch(/555.?0142/); expect(bt).not.toContain('BT-S7-4 Branch Road'); expect(bt).not.toMatch(/555.?0141/);
  });

  test('10005324 · On the legacy design the invoice Bill To block prints no phone @c10005324', async ({ s, page }) => {
    const B = nm('BT-S7-22 Branch'), P = nm('BT-S7-22 Payer'); const b = await cust(s, B, { address_1: 'BT-S7-22 Branch Road', telephone: '555-0221' }); const p = await cust(s, P, { address_1: 'BT-S7-22 Payer Road', telephone: '555-0222' });
    const id = await job(s, b, { payer: p, state: 'complete' });
    const design = async () => (await call(s, '/api/organizations/invoice-settings/view')).j?.data?.documentDesign; const was = await design();
    await call(s, '/api/organizations/invoice-settings/change-design', { documentDesign: 'legacy' });
    try {
      expect(await design(), 'precondition: legacy design').toBe('legacy');
      await openJob(page, id); await expect(body(page)).toContainText(B); await fin(page); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 1);           // steps 1–2
      await createInvoice(page); expect((await view(s, id)).status).toMatch(/invoiced/i); await stepShot(page, 3);                                                    // step 3
      const t = norm((await printPdf(page)).text); await stepShot(page, 4);                                                                                            // step 4
      expect(t).toContain(P); expect(t).toContain('BT-S7-22 Payer Road'); expect(t, 'no phone in the Bill To block').not.toMatch(/555.?022[12]/);
    } finally { await call(s, '/api/organizations/invoice-settings/change-design', { documentDesign: was || 'modern' }); expect(await design()).toBe(was || 'modern'); }
  });

  test('10005325 · Invoiced and billed to a payer: no banner for the customer own Credit Hold @c10005325', async ({ s, page }) => {
    const B = nm('BT-S7-23 Branch'), P = nm('BT-S7-23 Payer'); const b = await cust(s, B); const p = await cust(s, P);
    const w1 = await job(s, b, { payer: p, state: 'invoiced' }); const w2 = await job(s, b, { state: 'invoiced' }); await setCustomer(s, b, B, HOLDT);   // invoiced first, then put on hold
    await openJob(page, w2); await expect(body(page)).toContainText('Invoiced'); await expect(banner(page)).toHaveCount(0); await stepShot(page, 1);                  // step 1
    await openJob(page, w1); await expect(body(page)).toContainText('Invoiced'); await expect(banner(page)).toHaveCount(0); await stepShot(page, 2);                  // step 2
    expect((await badges(page)).join(' ')).not.toMatch(/credit hold/i);
  });

  // New Work Order prompts — [case, payer state, the customer's own state, expected prompt]
  for (const [id, k, mode] of [['10000750', 'S7-10', 'payer-hold'], ['10000922', 'S7-11', 'payer-over'], ['10005939', 'S7-34', 'self-hold'], ['10005940', 'S7-35', 'self-hold-default-ok'], ['10005941', 'S7-36', 'self-over'], ['10005942', 'S7-37', 'self-over-default-ok']] as const) {
    test(`${id} · New Work Order credit prompt (${mode}) @c${id}`, async ({ s, page }) => {
      const C = nm(`BT-${k} Branch`), P = nm(`BT-${k} Payer`); let cid: string;
      if (mode === 'payer-hold') { const p = await cust(s, P, HOLDT); cid = await cust(s, C, {}, { payer: p }); }
      else if (mode === 'payer-over') { const p = await cust(s, P, { ...NET, credit_limit: 100 }, { exempt: true }); await owe(s, p, '400.00'); cid = await cust(s, C, {}, { payer: p }); }
      else if (mode === 'self-hold') cid = await cust(s, C, HOLDT);
      else if (mode === 'self-over') { cid = await cust(s, C, { ...NET, credit_limit: 100 }, { exempt: true }); await owe(s, cid, '400.00'); }
      else if (mode === 'self-hold-default-ok') { const p = await cust(s, P); cid = await cust(s, C, HOLDT, { payer: p }); }
      else { const p = await cust(s, P, { ...NET, credit_limit: 500 }); cid = await cust(s, C, { ...NET, credit_limit: 100 }, { exempt: true, payer: p }); await owe(s, cid, '400.00'); }
      const unit = `BT-${k} Unit ${nm('').trim()}`; await asset(s, cid, unit);
      const n0 = ((await call(s, `/api/work-orders?search=${encodeURIComponent(C)}`)).j?.data?.collection || []).length;
      await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000);
      await page.locator('[data-test-id=button_new_work_order]').first().click(); const d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 1);          // step 1
      await pick(page, d, 'Customer', C, C); await pick(page, d, 'Asset', null, unit); await stepShot(page, 2);                                                         // steps 2–3
      await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3000); await stepShot(page, 4);                                              // step 4
      const conf = page.locator('.q-dialog:visible').filter({ hasText: /Are you sure|Credit Hold|credit limit/i }).last();
      if (mode === 'payer-hold') await expect(conf).toContainText(`Are you sure you want to open a new work order? The Bill To customer, ${P}, is on Credit Hold and the work order will not be able to be invoiced.`);
      if (mode === 'payer-over') await expect(conf).toContainText(`Are you sure you want to open a new work order? The Bill To customer, ${P}, is over their credit limit.`);
      if (mode === 'self-hold' || mode === 'self-over') { await expect(conf).toBeVisible(); await expect(conf).not.toContainText('The Bill To customer'); }
      if (mode.endsWith('default-ok')) { await expect(conf, 'no prompt: only the customer is on hold/over, not its default').toHaveCount(0); return; }
      await conf.getByRole('button', { name: /cancel/i }).first().click(); await page.waitForTimeout(2500); await stepShot(page, 5);                                     // step 5
      await expect(page.locator('.q-dialog:visible').filter({ hasText: /Are you sure/ })).toHaveCount(0);
      expect(((await call(s, `/api/work-orders?search=${encodeURIComponent(C)}`)).j?.data?.collection || []).length, 'no work order created').toBe(n0);
    });
  }

  test('10005328 · New Part Sale shows no prompt when the default Bill To is on Credit Hold @c10005328', async ({ s, page }) => {
    const B = nm('BT-S7-26 Branch'), P = nm('BT-S7-26 Hold Payer'); const p = await cust(s, P, HOLDT); const b = await cust(s, B, {}, { payer: p });
    // 15 Dec 2026: a customer re-saved with a default Bill To through the API can come back with no contact, and New Part Sale then saves nothing
    // (POST /api/part-sales 400 "Customer not found", customer_id null) — a customer made on screen always has one, so give it one
    await contact(s, b);
    await openCustomer(page, b); await page.locator('.q-tab').filter({ hasText: /^\s*Part Sales/ }).first().click(); await page.waitForTimeout(2000);
    await page.getByRole('button', { name: /new part sale/i }).first().click(); const d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 1);            // step 1
    await expect(d).toContainText(B); await stepShot(page, 2);                                                                                                         // step 2
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(5000); await stepShot(page, 3);                                                // step 3
    await expect(page.locator('.q-dialog:visible').filter({ hasText: /Are you sure|Credit Hold|credit limit/i })).toHaveCount(0); await closeDialogs(page);
    // v26.50.2 (16 Dec): a saved New Part Sale opens the "Add Part" window by itself — close it (nothing added) so the page can be used
    for (let k = 0; k < 2; k++) { const ap = page.locator('.q-dialog:visible').filter({ hasText: /Add Part/ }).last(); if (!(await ap.count())) break; await ap.locator('i, button').filter({ hasText: /^\s*close\s*$/ }).first().click().catch(async () => page.keyboard.press('Escape')); await page.waitForTimeout(1500); }
    await expect(body(page)).toContainText(B);
    await fin(page); await expect(banner(page)).toHaveText(HOLD(P)); await stepShot(page, 4);                                                                         // step 4
  });

  test('10005329 · Create Invoice on an old page bills the Bill To picked in another tab @c10005329', async ({ s, page }) => {
    const B = nm('BT-S7-27 Branch'), P1 = nm('BT-S7-27 First Payer'), P2 = nm('BT-S7-27 Second Payer'); const b = await cust(s, B); const p1 = await cust(s, P1); const p2id = await cust(s, P2);
    const id = await job(s, b, { payer: p1, state: 'complete' });
    await openFinance(page, id); const t2 = await page.context().newPage(); await openJob(t2, id);
    await expect(BT(t2)).toContainText(P1); await stepShot(page, 1);                                                                                                   // step 1
    await BT(t2).click(); await t2.waitForTimeout(1500); await BT(t2).locator('input').fill(P2); await t2.waitForTimeout(2500); await t2.locator('.q-menu:visible .q-item').filter({ hasText: P2 }).first().click(); await t2.waitForTimeout(2500);
    await expect(BT(t2)).toContainText(P2); await stepShot(page, 2);                                                                                                   // step 2
    await page.bringToFront(); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 3);                                                                       // step 3
    await ciBtn(page).click(); await page.waitForTimeout(5000); await stepShot(page, 4);                                                                               // step 4
    expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' ')), 'no message asks to reload').not.toMatch(/reload/i); await closeDialogs(page);
    expect((await view(s, id)).status).toMatch(/invoiced/i);
    const t = norm((await printPdf(page)).text); expect(t).toMatch(new RegExp('BILL TO.*' + esc(P2))); expect(t).not.toContain(P1); await stepShot(page, 5);         // step 5
    await openCustomer(page, p2id); await page.locator('.q-tab').filter({ hasText: /Invoices/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 6);   // step 6
    await expect(page.locator('main')).toContainText((await view(s, id)).display_number);
    await t2.close();
  });

  test('10005330 · Create Invoice on an old page invoices the work order current customer @c10005330', async ({ s, page }) => {
    const OLD = nm('BT-S7-28 Old'), NEW = nm('BT-S7-28 New'); const o = await cust(s, OLD); const n = await cust(s, NEW); await asset(s, n, 'BT-S7-28 New Unit');
    const id = await job(s, o, { state: 'complete' });
    await openFinance(page, id); const t2 = await page.context().newPage(); await openJob(t2, id);
    await t2.locator(`text=${OLD}`).first().hover(); await t2.waitForTimeout(800); await t2.locator('[data-test-id=customer_card_change_action]').first().click(); await t2.waitForTimeout(2500); await stepShot(page, 1);   // step 1
    const d = dlg(t2); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await t2.waitForTimeout(1500); await cf.locator('input').fill(NEW); await t2.waitForTimeout(2500);
    await t2.locator('.q-menu:visible .q-item').filter({ hasText: NEW }).first().click(); await t2.waitForTimeout(2000); await expect(cf).toContainText(NEW); await stepShot(page, 2);   // step 2
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await t2.waitForTimeout(2000); const op = t2.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); await t2.waitForTimeout(1200); }
    await d.getByRole('button', { name: /update customer/i }).click(); await t2.waitForTimeout(4000); await expect(t2.locator('body')).toContainText(NEW); await stepShot(page, 3);   // step 3
    await page.bringToFront(); await expect(ciBtn(page)).toBeVisible(); await stepShot(page, 4);                                                                       // step 4
    await ciBtn(page).click(); await page.waitForTimeout(5000); await stepShot(page, 5);                                                                               // step 5
    expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '))).not.toMatch(/reload/i); await closeDialogs(page);
    const w = await view(s, id); expect(w.status).toMatch(/invoiced/i); expect(w.company_name).toBe(NEW);
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 6);                       // step 6
    expect(norm((await printPdf(page)).text)).toMatch(new RegExp('BILL TO.*' + esc(NEW)));
    await t2.close();
  });

  test('10005331 · Invoiced work order: the Over Limit badge describes its payer; after Reverse and Change Customer it describes the new payer @c10005331', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub (live on this site, its service down on 16 Dec) blocks Reverse; the case is about the badge (L0844)
    const OLD = nm('BT-S7-29 Old'), OP = nm('BT-S7-29 Old Payer'), NEW = nm('BT-S7-29 New'), NP = nm('BT-S7-29 New Payer');
    const op = await cust(s, OP, { ...NET, credit_limit: 100 }); const np = await cust(s, NP, { ...NET, credit_limit: 5000 });
    const o = await cust(s, OLD, {}, { payer: op, exempt: true }); const n = await cust(s, NEW, {}, { payer: np }); await asset(s, n, 'BT-S7-29 New Unit');
    const W = await workOrder(s, o, 'BT-S7-29 Unit'); await fixedLine(s, W.id, '400.00'); await completeLines(s, W.id); await invoiceExact(s, W.id, '400.00'); const num0 = (await view(s, W.id)).display_number;
    await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);             // step 1
    await expect(BT(page)).toContainText(OP); await page.locator(`text=${OLD}`).first().hover(); await page.waitForTimeout(800); await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0); await stepShot(page, 2);   // step 2
    expect((await badges(page)).join(' ')).toMatch(/over limit/i); await stepShot(page, 3);                                                                            // step 3
    await fin(page); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); await stepShot(page, 4);                                                    // steps 4–5
    for (let i = 0; i < await kb.count(); i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); break; } await page.keyboard.press('Escape'); }
    await dlg(page).locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(5000); await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    expect((await view(s, W.id)).status).toMatch(/complete/i); await expect(BT(page)).toContainText(OP);
    await page.locator(`text=${OLD}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500); await stepShot(page, 6);   // step 6
    const d = dlg(page); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(NEW); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: NEW }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const opt = page.locator('.q-menu:visible .q-item').first(); if (await opt.count()) await opt.click(); await page.waitForTimeout(1200); }
    await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000); await stepShot(page, 7);                                      // step 7
    await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(NP);
    await openFinance(page, W.id); await createInvoice(page); const w = await view(s, W.id); expect(w.status).toMatch(/invoiced/i); expect(w.display_number).toBe(num0); await stepShot(page, 8);   // step 8
    const t = norm((await printPdf(page)).text); expect(t).toMatch(new RegExp('BILL TO.*' + esc(NP))); expect(t).toMatch(new RegExp('CUSTOMER.*' + esc(NEW))); await stepShot(page, 9);   // step 9
  });

  test('10000881 · A self-billed customer on Credit Hold is refused an invoice with its own message @c10000881', async ({ s, page }) => {
    const S = nm('BT-REL-4 Solo'); const so = await cust(s, S); const id = await job(s, so, { state: 'complete' });
    await openFinance(page, id); await expect(ciBtn(page)).toBeEnabled(); await expect(banner(page)).toHaveCount(0); await stepShot(page, 1);                          // step 1
    const t2 = await page.context().newPage(); const d = await editCustomer(t2, so); await stepShot(page, 2);                                                          // steps 2–3
    await chooseTerm(t2, d, 'Credit Hold'); await saveDialog(t2, d); await expect(t2.locator('main')).toContainText('Credit Hold'); await stepShot(page, 4);           // steps 4–5
    await page.bringToFront(); await expect(ciBtn(page)).toBeEnabled(); await expect(banner(page)).toHaveCount(0); await stepShot(page, 6);                            // step 6
    await ciBtn(page).click(); await page.waitForTimeout(3000); await stepShot(page, 7);                                                                               // step 7
    await expect(page.locator('.q-notification:visible').filter({ hasText: 'Cannot invoice this customer. Customer is on Credit Hold' }).first()).toBeVisible();
    expect((await view(s, id)).invoice_id ?? null).toBeFalsy();
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await expect(banner(page)).toHaveText(SELF_HOLD); await expect(cbt(page)).toHaveCount(0); await stepShot(page, 8);   // step 8
    expect((await view(s, id)).status).toMatch(/complete/i);
    await t2.close();
  });

  test('10005475 · A part sale Credit Hold badge describes its payer @c10005475', async ({ s, page }) => {
    const B = nm('BT-S7-31 Branch'), HP = nm('BT-S7-31 Hold Payer'), HB = nm('BT-S7-31 Held Branch'), GP = nm('BT-S7-31 Good Payer');
    const b = await cust(s, B); const hp = await cust(s, HP, HOLDT); const hb = await cust(s, HB, HOLDT); const gp = await cust(s, GP);
    const p1 = await job(s, b, { ps: true, payer: hp }); const p2 = await job(s, hb, { ps: true, payer: gp });
    await openJob(page, p1, true); expect((await badges(page)).join(' ')).toMatch(/credit hold/i); await stepShot(page, 1);                                            // step 1
    await openJob(page, p2, true); expect((await badges(page)).join(' ')).not.toMatch(/credit hold/i); await stepShot(page, 2);                                        // step 2
  });

  test('10005476 · A part sale Over Limit badge measures its payer @c10005476', async ({ s, page }) => {
    const B = nm('BT-S7-32 Branch'), P = nm('BT-S7-32 Payer'); const b = await cust(s, B); const p = await cust(s, P, { ...NET, credit_limit: 500 }, { exempt: true }); await owe(s, p, '600.00');
    const p1 = await job(s, b, { ps: true, payer: p }); const p2 = await job(s, b, { ps: true });
    await openJob(page, p2, true); expect((await badges(page)).join(' ')).not.toMatch(/over limit/i); await stepShot(page, 1);                                         // step 1
    await openJob(page, p1, true); expect((await badges(page)).join(' ')).toMatch(/over limit/i); await stepShot(page, 2);                                             // step 2
  });

  test('10005913 · Putting a payer on Credit Hold in Edit Customer shows no warning @c10005913', async ({ s, page }) => {
    const B = nm('BT-S7-30 Branch'), P = nm('BT-S7-30 Payer'); const b = await cust(s, B); const p = await cust(s, P); const id = await job(s, b, { payer: p, state: 'complete' });
    const d = await editCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                             // steps 1–2
    await chooseTerm(page, d, 'Credit Hold'); await stepShot(page, 3);                                                                                                 // step 3
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3000); await stepShot(page, 4);                                               // step 4
    await expect(page.locator('.q-dialog:visible')).toHaveCount(0); expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '))).not.toMatch(/work order/i);
    await openJob(page, id); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 5);                         // step 5
  });
  test('10001735 · The Credit Hold banner keeps long or unusual payer names inside it @c10001735', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const B = nm('BT-S7-21 Branch'), L = `BT-S7-21 NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, Y = nm('BT-S7-21 A&B "Fleet" O\'Neil < Parts > & Sons');
    const b = await cust(s, B); const l = await cust(s, L, HOLDT); const y = await cust(s, Y);
    const j1 = await job(s, b, { payer: l, state: 'complete' }), j2 = await job(s, b, { payer: y, state: 'complete' });
    const xs = async () => ({ heads: await page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left))), tabs: await page.locator('main .q-tab:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left))) });
    await openJob(page, j2); await expect(banner(page), 'no Credit Hold banner').toHaveCount(0); const before = await xs(); await stepShot(page, 1);                   // steps 1–2
    const d = await editCustomer(page, y); await expect(page.locator('main')).toContainText(Y); await stepShot(page, 3);                                               // steps 3–4
    await chooseTerm(page, d, 'Credit Hold'); await stepShot(page, 5);                                                                                                 // step 5
    await saveDialog(page, d); await stepShot(page, 6);                                                                                                                 // step 6
    await openJob(page, j2); await expect(banner(page)).toHaveText(HOLD(Y)); await stepShot(page, 7);                                                                  // step 7: the name exactly as saved
    expect(await xs(), 'headings and tabs keep their left-right place').toEqual(before);
    await openJob(page, j1); await expect(banner(page)).toHaveText(HOLD(L)); await stepShot(page, 8);                                                                  // step 8
    const bb = (await banner(page).boundingBox())!, vw = page.viewportSize()!.width; expect(bb.x + bb.width, 'the banner text stays inside the window').toBeLessThanOrEqual(vw);
    const cb = (await cbt(page).boundingBox())!; expect(cb.x >= 0 && cb.x + cb.width <= vw, 'Change Bill To fully visible').toBeTruthy();
    const overlap = !(bb.x + bb.width <= cb.x || cb.x + cb.width <= bb.x || bb.y + bb.height <= cb.y || cb.y + cb.height <= bb.y); expect(overlap, 'the text does not cover Change Bill To').toBeFalsy();
  });

  test('10005914 · Moving a payer to Credit Hold with Move Customers shows no warning @c10005914', async ({ s, page }) => {
    const T = nm('BT-S7-33 Term'), B = nm('BT-S7-33 Branch'), P = nm('BT-S7-33 Payer');
    await page.goto(`${APP}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500);            // a term made for this run on the Credit Terms page
    await page.locator('main button[aria-label="New Credit Term"]').first().click(); await page.waitForTimeout(1500); const nd = page.locator('.q-dialog').last();
    await nd.locator('input[aria-label="Name"]').fill(T); await nd.getByText('Due Net X days').click(); await nd.locator('input[aria-label="Days"]').fill('30');
    await nd.getByRole('button', { name: 'Create Credit Term' }).click(); await page.waitForTimeout(3000); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
    const b = await cust(s, B); const p = await cust(s, P, { credit_term: T, credit_limit: 500 }); const id = await job(s, b, { payer: p, state: 'complete' });
    await page.goto(`${APP}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500);
    await page.locator(`main button[aria-label="Actions for ${T}"]`).first().click(); await page.waitForTimeout(1200); await stepShot(page, 1);                       // step 1
    await expect(page.locator('.q-menu').last()).toContainText('Move Customers');
    await page.locator('.q-menu').last().getByText('Move Customers', { exact: true }).first().click(); await page.waitForTimeout(2500); const d = dlg(page); await stepShot(page, 2);   // step 2
    await expect(d).toContainText(`Move Customers from ${T}`); await expect(d).toContainText(P);
    const mt = d.locator('.q-field').filter({ hasText: 'Move To' }).first(); await mt.click(); await page.waitForTimeout(1500); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: 'Credit Hold' }).first(); await stepShot(page, 3);   // step 3
    for (let i = 0; i < 40 && !(await it.count()); i++) { const m = page.locator('.q-menu:visible').last(); const bb = await m.boundingBox(); if (!bb) break; await page.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.mouse.wheel(0, 200); await page.waitForTimeout(300); }
    await it.click(); await page.waitForTimeout(1200); await expect(d).toContainText('Their credit limit will be set to $0.');
    await d.getByRole('button', { name: /Move 1 Customer/i }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 4);                                // step 4
    const c2 = page.locator('.q-dialog:visible').filter({ hasText: "Set 1 customer's credit limit to $0?" }).last(); await expect(c2).toBeVisible(); expect(norm(await c2.innerText())).not.toMatch(/work order/i);
    await c2.getByRole('button', { name: /Set Limits To \$0 And Move/i }).first().click(); const seen: string[] = []; await stepShot(page, 5);                          // step 5
    for (let i = 0; i < 10; i++) { await page.waitForTimeout(400); for (const t of await page.locator('.q-notification:visible, .q-dialog:visible').allInnerTexts()) seen.push(norm(t)); }
    expect(seen.join(' | ')).toContain('1 customer moved to Credit Hold.'); expect(seen.join(' | '), 'nothing about work orders billed to the payer').not.toMatch(/work order/i);
    await openJob(page, id); await expect(banner(page)).toHaveText(HOLD(P)); await expect(cbt(page)).toBeVisible(); await stepShot(page, 6);                         // step 6
  });
  /** 16 Dec 2026 (Staging): the site precondition is made here when the site lacks it — tier TIER with General Matrix at 10% markup
   *  (the route measured on qb1 14 Dec, run62/t05_createtier.mjs + t08_setrule.mjs): Settings → Pricing → New Tier → "Tier name" → Create Tier,
   *  then General Matrix (edit_note) → the tier's column → Markup % → 10 in every cost range → Save (+ confirm). Read back on the Tiers list. */
  async function ensureTier(page: Page, TIER: string) {
    await page.goto(`${APP}/administration/pricing`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    if ((await page.locator('main').innerText()).includes(TIER)) return;
    await page.goto(`${APP}/administration/pricing/tiers/new`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    await page.getByLabel('Tier name').fill(TIER); await page.getByRole('button', { name: 'Create Tier' }).click(); await page.waitForTimeout(5000);
    if (!/\/tiers\/[0-9a-f-]{36}/.test(page.url())) { console.log('Create Tier did not open a tier page (already exists?):', (await page.locator('main').innerText()).slice(0, 300)); return; }
    await page.locator('tr').filter({ hasText: 'General Matrix' }).first().locator('button').filter({ hasText: 'edit_note' }).first().click(); await page.waitForTimeout(4000);
    const head = page.locator('th, .q-th').filter({ hasText: TIER }).first(); await head.locator('.q-field, .q-select, [role=combobox], button').first().click(); await page.waitForTimeout(1200);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Markup/ }).first().click(); await page.waitForTimeout(1500);
    const ins = page.locator(`input[aria-label*=" to $"][aria-label*="${TIER}"]`); const k = await ins.count(); expect(k, 'tier cost-range boxes').toBeGreaterThan(0);
    for (let i = 0; i < k; i++) await ins.nth(i).fill('10');
    await page.getByRole('button', { name: 'Save' }).click(); await page.waitForTimeout(3000);
    const conf = page.locator('.q-dialog:visible .q-btn').filter({ hasText: /Save|Confirm|Apply/ }); if (await conf.count()) { await conf.last().click(); await page.waitForTimeout(3000); }
    await page.goto(`${APP}/administration/pricing`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    // 16 Dec 2026: Staging has ~90 tiers and the list is paged, so the new tier may not be on the first page — the test's own step (the tier offered
    // in the customer's Work Order Tier list) is the proof; here only record what the list shows.
    console.log('tier list shows the tier on page 1:', (await page.locator('main').innerText()).includes(TIER));
  }
  // PRD v33 S7-R3 (run62/s17tier.mjs). SITE PRECONDITION: a second pricing tier (default "BT-S7-3 Tier ZZAUTOTEST", General Matrix 10% markup) whose
  // price differs from Default (300% for a $0–$10 cost) — Settings → Pricing → Tiers. A $5.00 part: $20.00 on Default, $5.50 on the second tier.
  test('10006523 · The work order is priced on the customer\'s tier, never the Bill To\'s @c10006523', async ({ s, page }) => {
    const TIER = process.env.BT_TIER || 'BT-S7-3 Tier ZZAUTOTEST'; await ensureTier(page, TIER); const Wk = nm('BT-S7-3 Work'), P = nm('BT-S7-3 Payer'); const w = await customer(s, Wk); const p = await customer(s, P);
    const d0 = await editCustomer(page, p); const tf = d0.locator('.q-field').filter({ hasText: /Work Order Tier/ }).first(); await tf.click(); await page.waitForTimeout(1500); await tf.locator('input').first().fill(TIER).catch(() => {}); await page.waitForTimeout(2000);   // the payer on the second tier — 16 Dec (Staging ~90 tiers): type to filter, the list shows only the first ones
    const opt = page.locator('.q-menu:visible .q-item').filter({ hasText: TIER }).first(); await expect(opt, `site precondition: pricing tier "${TIER}"`).toBeVisible(); await opt.click(); await page.waitForTimeout(800); await saveDialog(page, d0);
    await expect(page.locator('main')).toContainText(TIER);
    const W = await workOrder(s, w, 'BT-S7-3 Unit'), PW = await workOrder(s, p, 'BT-S7-3 Payer Unit');
    const dg = () => page.locator('.q-dialog:visible').last(); const A = (n: string) => dg().locator(`input[aria-label="${n}"]`).first();
    const addPart = async (title: string, pn: string) => { await page.locator('main .q-tab').filter({ hasText: /^Lines/ }).first().click().catch(() => {}); await page.waitForTimeout(2000);
      await stopAutoNewLine(page); await page.locator('main .q-btn').filter({ hasText: /^New Line$/ }).first().click(); await page.waitForTimeout(2500);
      const t = dg().locator('label').filter({ hasText: /Title/ }).first().locator('input'); await t.click(); await t.fill(title); await page.waitForTimeout(800); await t.press('Tab'); await page.waitForTimeout(800);
      await page.locator('.q-btn').filter({ hasText: 'Save & Add Part' }).first().click(); await page.waitForTimeout(3000);
      await A('Part number').fill(pn); await page.waitForTimeout(1500); await page.keyboard.press('Tab'); await page.waitForTimeout(800); await A('Description').fill('ZZAUTOTEST tier part'); await A('Quantity').fill('1'); await A('Cost').fill('5.00'); await A('Cost').press('Tab'); await page.waitForTimeout(2500);
      const sell = await A('Sell price').inputValue(); await dg().locator('.q-btn').filter({ hasText: 'Save & Close' }).first().click(); await page.waitForTimeout(3500); return sell; };
    const partRow = async (pn: string) => { await page.locator('main .q-tab').filter({ hasText: /^Parts/ }).first().click(); await page.waitForTimeout(3000); // 15 Dec 2026: the Parts tab rows are now editable fields — the part number and prices sit in input VALUES, so the row is read as text + values
      return page.locator('main tbody tr').evaluateAll((rows, want) => { for (const r of rows) { const vals = [...r.querySelectorAll('input')].map((i) => (i as HTMLInputElement).value); const txt = (r as HTMLElement).innerText + ' ' + vals.join(' '); if (txt.includes(want as string)) return txt.replace(/\s+/g, ' ').trim(); } return ''; }, pn); };
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(Wk); await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 1);   // step 1
    expect(await addPart('ZZ tier check 1', 'ZZ-TIER-1'), 'Default tier: 300% on $5.00').toMatch(/^\$?\s*20(\.00)?$/); await stepShot(page, 2);                        // step 2
    let r = await partRow('ZZ-TIER-1'); expect(r).toContain('20.00'); expect(r).toContain('Default');
    await page.locator('main .q-tab').filter({ hasText: /^Lines/ }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 3);                      // step 3
    await BT(page).click(); await page.waitForTimeout(1500); await BT(page).locator('input').fill(P); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: P }).first().click(); await page.waitForTimeout(2500); await expect(BT(page)).toContainText(P);
    r = await partRow('ZZ-TIER-1'); expect(r, 'the Bill To change did not reprice').toContain('20.00'); expect(r).toContain('Default'); await stepShot(page, 4);           // step 4
    expect(await addPart('ZZ tier check 2', 'ZZ-TIER-2'), "the customer's tier, not the payer's ($5.50)").toMatch(/^\$?\s*20(\.00)?$/); await stepShot(page, 5);        // step 5
    expect(await partRow('ZZ-TIER-2')).toContain('Default');
    await openJob(page, PW.id); expect(await addPart('ZZ tier check control', 'ZZ-TIER-C'), 'positive control: the second tier prices $5.50').toMatch(/^\$?\s*5\.50$/); await stepShot(page, 6);   // step 6
  });
});

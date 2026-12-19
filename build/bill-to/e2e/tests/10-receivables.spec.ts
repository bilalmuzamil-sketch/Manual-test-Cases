// 10 · Receivables follow the Bill To — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10 Dec 2026, run62/s10a.mjs, s10b.mjs, seed10.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 10 — quoted in the manual case.
// Not automated yet (see README): 10000778 and 10000784 (returned-part credits — still to write), 10001737 (layout picture check),
// 10000785 (Staging - release day).
// TRAPS: the Invoices tab's toolbar (New Payment, Print statement) is NOT inside <main>; a row's tick box shows on hover (force click);
// the payment window's method field is clicked through its input (the label click is intercepted — p44).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, asset, workOrder, billTo, fixedLine, completeLines, invoiceExact, approve, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { clickCreateInvoice, openCustomer, openJob, dlg, menuItems, woBillTo, norm, settleAfterCreateInvoice, overflowing, saveCustomerWindow , hideAccountingHub, settle, reloadPage } from '../fixtures/ui.js';
import { openFinance, printPdf, blockOf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

async function exemptCustomer(s: any, name: string) { const id = await customer(s, name, null, { shop_supplies_charge: 0 }); await setCustomer(s, id, name, { shop_supplies_charge: 0 }, EXEMPT); return id; }
/** A work order for `cid` billed to `payer`, invoiced today for exactly `amt` (tax Exempt customer, one fixed line). */
async function invoicedFor(s: any, cid: string, payer: string | null, amt: string) { const w = await workOrder(s, cid, 'BT-S10 Unit'); if (payer) await billTo(s, w.id, payer); await fixedLine(s, w.id, amt); await completeLines(s, w.id); await invoiceExact(s, w.id, amt); return { id: w.id, number: (await view(s, w.id)).display_number }; }
async function tab(page: Page, id: string, t: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await page.waitForTimeout(2000); await settle(page, 15_000); }   // (h2) network quiet up to 15 s, not a fixed 4 s
// headings carry the sort icon's ligature word ("No. arrow_drop_up", run62/ev/296750) — strip it before comparing
const heads = (page: Page) => page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, '').replace(/\s+/g, ' ').trim()));
/** A/R Aging Summary: narrow to customers with the report's own Customer filter (the list is long; a search box is not there). */
async function agingFor(page: Page, names: string[]) {
  await page.goto(`${APP}/reports/ar-aging-summary`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
  await page.locator('main').getByText(/Customer:\s*All customers/).first().click(); await page.waitForTimeout(1500); const f = page.locator('.q-menu:visible input').first();
  for (const n of names) { await f.fill(n); await page.waitForTimeout(3000); const o = page.locator('.q-menu:visible').getByText(n, { exact: true }).first(); if (await o.count()) await o.click(); await page.waitForTimeout(800); }
  await page.keyboard.press('Escape'); await page.waitForTimeout(5000);
}
const row = (page: Page, num: string) => page.locator('main tbody tr:visible').filter({ hasText: num }).first();
/** The text of a row's cell under a header (by the header's index). */
async function cell(page: Page, num: string, header: string) { const h = await heads(page); const i = h.findIndex((x) => x === header); if (i < 0) return null; return norm(await row(page, num).locator('td').nth(i).innerText()); }
async function tick(page: Page, num: string) { const r = row(page, num); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1200); }
const newPayment = (page: Page) => page.locator('button:visible').filter({ hasText: /New Payment/i }).first();
/** 19 Dec 2026 (proof headed3-10, 10000780): Staging can answer "could not load" as New Payment is clicked; the page guard then reloads the page,
 *  which drops the ticked invoices and the payment window. Click New Payment; if the window has not opened listing every invoice in `nums`, rebuild
 *  the screen with `redo` (the ticks) and click ONCE more. A second miss returns the window as it is, so the test's own checks fail it. */
async function payWindow(page: Page, nums: string[], redo: () => Promise<void>) {
  for (let a = 0; ; a++) {
    await newPayment(page).click(); await page.waitForTimeout(3000); const d = dlg(page);
    if (a >= 1 || (await Promise.all(nums.map((n) => d.getByText(n).count()))).every((c) => c > 0)) return d;
    console.log(`New Payment: the window did not open with ${nums.join(', ')} (the page was reloaded?) — rebuilding the screen and clicking once more`); await redo();
  }
}
async function pickMethod(page: Page, d: ReturnType<typeof dlg>) { await d.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(800); }
const submitPayment = (d: ReturnType<typeof dlg>) => d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click();

test.describe('10 · Receivables follow the Bill To', () => {

  test('10000774 · An invoice billed to the payer sits on the payer tab, A/R Aging and statement @c10000774', async ({ s, page }) => {
    const B = nm('BT-S10-1 Branch'), P = nm('BT-S10-1 Payer'); const b = await exemptCustomer(s, B); const p = await customer(s, P); const J = await invoicedFor(s, b, p, '210.00');
    await tab(page, p, 'Invoices'); await expect(row(page, J.number)).toContainText('$210.00'); expect(await cell(page, J.number, 'Customer')).toBe(B); await stepShot(page, 1);   // step 1
    expect(norm(await row(page, J.number).innerText()).match(/\$210\.00/g)?.length, 'Total and Balance $210.00').toBeGreaterThanOrEqual(2);
    const stP = norm((await printPdf(page, () => page.locator('[data-test-id=button_print_statement]').first().click())).text); await stepShot(page, 4);              // step 4
    expect(stP).toContain(J.number); expect(stP).toContain('210.00');
    await tab(page, b, 'Invoices'); await expect(page.locator('main')).not.toContainText(J.number); await stepShot(page, 2);                                          // step 2
    const sb = page.locator('[data-test-id=button_print_statement]').first(); await stepShot(page, 5);                                                                  // step 5: nothing to show, or no such invoice and $0.00
    if (await sb.isEnabled().catch(() => false)) { const stB = norm((await printPdf(page, () => sb.click())).text); expect(stB).not.toContain(J.number); }
    await agingFor(page, [P, B]); await stepShot(page, 3);                                                                                                            // step 3
    const pr = page.locator('main tbody tr:visible').filter({ hasText: P }).first(); await expect(pr).toContainText('$210.00');
    const br = page.locator('main tbody tr:visible').filter({ hasText: B }); if (await br.count()) await expect(br.first()).not.toContainText('$210.00');
  });

  test('10000777 · A deposit lands on the account of the Bill To at the time it is taken @c10000777', async ({ s, page }) => {
    const B = nm('BT-S10-2 Branch'), P = nm('BT-S10-2 Payer'); const b = await customer(s, B); const p = await customer(s, P);
    const w = await workOrder(s, b, 'BT-S10-2 Unit'); await billTo(s, w.id, p); await approve(s, w.id);
    await openFinance(page, w.id); await expect(page.locator('button:visible', { hasText: 'Add Deposit' }).first()).toBeVisible(); await stepShot(page, 1);           // step 1
    await page.locator('button:visible', { hasText: 'Add Deposit' }).first().click(); await page.waitForTimeout(2500); const d = dlg(page); await stepShot(page, 2);    // step 2
    const amt = d.locator('label').filter({ hasText: /Amount/ }).first().locator('input'); await amt.fill('50.00'); await expect(amt).toHaveValue('50.00'); await stepShot(page, 3);   // step 3
    await d.locator('label').filter({ hasText: /Payment Method|Method/ }).first().click(); await page.waitForTimeout(1200); await stepShot(page, 4);                  // step 4
    await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(800);
    await d.locator('button').filter({ hasText: /^\s*(Record Deposit|Save|Add Deposit)\s*$/ }).last().click(); await page.waitForTimeout(4000); await stepShot(page, 5);   // step 5
    await expect(page.locator('main')).toContainText('$50.00');
    await expect(woBillTo(page)).toContainText(P); await stepShot(page, 6);                                                                                            // step 6
    const bb = (await woBillTo(page).boundingBox())!; await page.mouse.move(5, 300); await page.mouse.move(bb.x + 40, bb.y + bb.height / 2); await page.waitForTimeout(4500); await stepShot(page, 7);   // step 7
    expect(norm((await page.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' '))).toContain(`This work order has a $50.00 deposit from ${P}. Reverse it, change the Bill To, then take the deposit again under the new Bill To.`);
    expect(norm(await woBillTo(page).innerText())).not.toContain('arrow_drop_down');
    await tab(page, p, 'Deposits'); await expect(row(page, w.number)).toContainText('$50.00'); await stepShot(page, 8);                                                // step 8
    await tab(page, b, 'Deposits'); await expect(page.locator('main')).not.toContainText(w.number); await stepShot(page, 9);                                          // step 9
  });

  test('10000779 · One payment from the payer settles its invoices for two different customers @c10000779', async ({ s, page }) => {
    const P = nm('BT-S10-4 Payer'), A = nm('BT-S10-4 Alpha Branch'), Bv = nm('BT-S10-4 Bravo Branch'); const p = await customer(s, P); const a = await exemptCustomer(s, A); const bv = await exemptCustomer(s, Bv);
    const J1 = await invoicedFor(s, a, p, '120.00'), J2 = await invoicedFor(s, bv, p, '80.50');
    await tab(page, p, 'Invoices'); expect(await cell(page, J1.number, 'Customer')).toBe(A); expect(await cell(page, J2.number, 'Customer')).toBe(Bv); await stepShot(page, 1);   // step 1
    await tick(page, J1.number); await tick(page, J2.number); await expect(newPayment(page)).toBeEnabled(); await stepShot(page, 2);                                     // steps 2–3
    const d = await payWindow(page, [J1.number, J2.number], async () => { await tab(page, p, 'Invoices'); await tick(page, J1.number); await tick(page, J2.number); }); await stepShot(page, 4);                                                     // step 4
    await expect(d).toContainText(J1.number); await expect(d).toContainText(J2.number); await expect(d).toContainText('$200.50');
    await pickMethod(page, d); await stepShot(page, 5);                                                                                                                 // step 5
    await submitPayment(d); await page.waitForTimeout(5000); expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '))).not.toMatch(/error|failed|cannot/i); await stepShot(page, 6);   // step 6
    expect(Number((await view(s, J1.id)).invoice_balance)).toBe(0); expect(Number((await view(s, J2.id)).invoice_balance)).toBe(0); await stepShot(page, 7);            // step 7
    await reloadPage(page); await page.waitForTimeout(5000);
  });

  test('10000780 · Paying an invoice that moved to another payer is refused with an error toast @c10000780', async ({ s, page }) => {
    const B = nm('BT-S10-5 Branch'), P = nm('BT-S10-5 Payer'), NP = nm('BT-S10-5 New Payer'); const b = await exemptCustomer(s, B); const p = await customer(s, P); const np = await customer(s, NP);
    const J = await invoicedFor(s, b, p, '210.00');
    await tab(page, p, 'Invoices'); await tick(page, J.number); await stepShot(page, 1);                                                                               // step 1
    const d = await payWindow(page, [J.number], async () => { await tab(page, p, 'Invoices'); await tick(page, J.number); }); await expect(d).toContainText(J.number); await expect(d).toContainText('$210.00'); await stepShot(page, 2);   // step 2
    const t2 = await page.context().newPage(); await openFinance(t2, J.id); await expect(t2.locator('main').getByText(/Invoice:/).first()).toBeVisible({ timeout: 60_000 }); await stepShot(page, 3);   // wait for the invoice before its menu (see 05 10005317)                                                                   // step 3: Reverse in the second tab
    const kb = t2.locator('main i').filter({ hasText: /^more_vert$/ }); for (let i = 0; i < await kb.count(); i++) { await kb.nth(i).click(); await t2.waitForTimeout(1200); const it = t2.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); break; } await t2.keyboard.press('Escape'); }
    await dlg(t2).locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click().catch(() => {}); await t2.waitForTimeout(5000); expect((await view(s, J.id)).status).toMatch(/complete/i);
    await t2.reload({ waitUntil: 'domcontentloaded' }); await t2.waitForTimeout(5000); await expect(woBillTo(t2)).toContainText(P); expect(norm(await woBillTo(t2).innerText())).toContain('arrow_drop_down'); await stepShot(page, 4);   // step 4
    await woBillTo(t2).click(); await t2.waitForTimeout(1500); await woBillTo(t2).locator('input').fill(NP); await t2.waitForTimeout(2500); await t2.locator('.q-menu:visible .q-item').filter({ hasText: NP }).first().click(); await t2.waitForTimeout(2500);
    await expect(woBillTo(t2)).toContainText(NP); await stepShot(page, 5);                                                                                             // step 5
    await t2.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await t2.waitForTimeout(4000); await clickCreateInvoice(t2); await stepShot(page, 6);   // step 6
    expect((await view(s, J.id)).status).toMatch(/invoiced/i); expect((await view(s, J.id)).bill_to_company_name).toBe(NP);
    await page.bringToFront(); await pickMethod(page, d); await stepShot(page, 7);                                                                                    // step 7
    const before = (await call(s, `/api/customer-account/list-unpaid-transaction?accountId=${(await view(s, J.id)).customer_account_id}&openOnly=true`)).j;
    await submitPayment(d); await page.waitForTimeout(4000); await stepShot(page, 8);                                                                                  // step 8: refused with an error message
    expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' ')), 'an error message instead of a payment confirmation').not.toBe('');
    await tab(page, p, 'Payments'); await expect(page.locator('main')).not.toContainText(J.number); await stepShot(page, 9);                                          // step 9 (no payment for this invoice)
    await tab(page, np, 'Invoices'); await expect(row(page, J.number)).toContainText('$210.00'); expect(Number((await view(s, J.id)).invoice_balance)).toBe(210); await stepShot(page, 10);   // step 10
    void before; await t2.close();
  });

  test('10000781 · The payer Invoices tab Customer column keeps the name saved on the invoice @c10000781', async ({ s, page }) => {
    const B = nm('BT-S10-6 Branch'), P = nm('BT-S10-6 Payer'); const b = await exemptCustomer(s, B); const p = await exemptCustomer(s, P);
    const J1 = await invoicedFor(s, b, p, '100.00'), J2 = await invoicedFor(s, p, null, '100.00');
    await tab(page, p, 'Invoices'); const h = await heads(page); expect(h.indexOf('Customer'), 'Customer right after No.').toBe(h.indexOf('No.') + 1); expect(h.indexOf('Memo')).toBe(h.indexOf('Customer') + 1); await stepShot(page, 1);   // step 1
    expect(await cell(page, J1.number, 'Customer')).toBe(B); expect(await cell(page, J2.number, 'Customer')).toBe('');
    await page.locator('button:visible').filter({ hasText: /^\s*(search\s*)?Search\s*$/ }).first().click(); await page.waitForTimeout(1200); await stepShot(page, 2);  // step 2
    const sr = page.locator('input[type=search]:visible, input[type=text]:visible').first(); await sr.fill(J2.number); await page.waitForTimeout(3500);
    await expect(page.locator('main tbody tr:visible')).toHaveCount(1); expect(await heads(page)).toContain('Customer'); expect(await cell(page, J2.number, 'Customer')).toBe('');
    await sr.fill(''); await page.waitForTimeout(3500); await expect(row(page, J1.number)).toBeVisible(); await expect(row(page, J2.number)).toBeVisible(); await stepShot(page, 3);   // step 3
    await openCustomer(page, b); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2500); const d = dlg(page); await stepShot(page, 4);   // steps 4–5
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(`${B} Renamed`); await saveCustomerWindow(page); await stepShot(page, 6);   // steps 6–7 (Tab, then Save — L0857)
    await expect(page.locator('main')).toContainText(`${B} Renamed`, { useInnerText: true });
    await tab(page, p, 'Invoices'); expect(await cell(page, J1.number, 'Customer'), 'the name saved on the invoice').toBe(B); await stepShot(page, 8);                  // step 8
  });

  test('10000782 · No Customer column on an Invoices tab with no invoice billed for someone else @c10000782', async ({ s, page }) => {
    const S1 = nm('BT-S10-7 Solo'), P = nm('BT-S10-7 Payer'); const so = await exemptCustomer(s, S1); const p = await customer(s, P);
    const A1 = await invoicedFor(s, so, null, '100.00'), A2 = await invoicedFor(s, so, null, '100.00'), J = await invoicedFor(s, so, p, '100.00');
    await tab(page, so, 'Invoices'); await expect(row(page, A1.number)).toBeVisible(); await expect(row(page, A2.number)).toBeVisible(); await stepShot(page, 1);        // step 1
    const h = await heads(page); expect(h).not.toContain('Customer'); expect(h.indexOf('Memo')).toBe(h.indexOf('No.') + 1); await expect(page.locator('main')).not.toContainText(J.number);
    await tab(page, p, 'Invoices'); const h2 = await heads(page); expect(h2.indexOf('Customer')).toBe(h2.indexOf('No.') + 1); expect(await cell(page, J.number, 'Customer')).toBe(S1); await stepShot(page, 2);   // step 2
  });
  for (const [id, k, billed] of [['10005341', 'S10-10', false], ['10005943', 'S10-11', true]] as const) {
    test(`${id} · ${billed ? 'Invoiced bill-to' : 'Self-billed invoiced'} work order: after Reverse and Change Customer, a payment lands on the new ${billed ? 'payer' : 'customer'} @c${id}`, async ({ s, page }) => {
      const O = nm(billed ? `BT-${k} Branch One` : `BT-${k} Original`), N = nm(billed ? `BT-${k} Branch Two` : `BT-${k} New`), P1 = nm(`BT-${k} Payer One`), P2 = nm(`BT-${k} Payer Two`);
      const p1 = billed ? await exemptCustomer(s, P1) : null; const p2 = billed ? await exemptCustomer(s, P2) : null;
      const o = await customer(s, O, p1, { shop_supplies_charge: 0 }); await setCustomer(s, o, O, { shop_supplies_charge: 0, ...(p1 ? { default_bill_to_company_id: p1 } : {}) }, EXEMPT);
      const n = await customer(s, N, p2, { shop_supplies_charge: 0 }); await setCustomer(s, n, N, { shop_supplies_charge: 0, ...(p2 ? { default_bill_to_company_id: p2 } : {}) }, EXEMPT); await asset(s, n, `BT-${k} New Unit`);
      const J = await invoicedFor(s, o, null, '100.00'); const BT1 = billed ? P1 : /This customer/i, BT2 = billed ? P2 : /This customer/i, payTo = billed ? p2! : n, notTo = billed ? p1! : o;
      await openJob(page, J.id); await expect(page.locator('body')).toContainText(O); await expect(page.locator('body')).toContainText(/Invoiced/); await stepShot(page, 1);   // step 1
      await expect(woBillTo(page)).toContainText(BT1); expect(norm(await woBillTo(page).innerText())).not.toContain('arrow_drop_down'); await stepShot(page, 2);         // step 2: locked
      await page.locator(`text=${O}`).first().hover(); await page.waitForTimeout(800); await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);
      await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 3);                                   // step 3
      const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
      for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
      expect(found, 'the invoice menu offers Reverse').toBeTruthy(); const cd = dlg(page); await expect(cd).toBeVisible();
      await cd.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(5000); await reloadPage(page); await page.waitForTimeout(5000); await stepShot(page, 4);   // step 4
      expect((await view(s, J.id)).status).toMatch(/complete/i); await expect(woBillTo(page)).toContainText(BT1); expect(norm(await woBillTo(page).innerText())).toContain('arrow_drop_down');
      await page.locator(`text=${O}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500); await stepShot(page, 5);   // step 5
      const d = dlg(page); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(N); await page.waitForTimeout(2500); await stepShot(page, 6);   // step 6
      await page.locator('.q-menu:visible .q-item').filter({ hasText: N }).first().click(); await page.waitForTimeout(2000);
      const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); await page.waitForTimeout(1200); }
      await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000); await openJob(page, J.id);
      await expect(page.locator('body')).toContainText(N); await expect(woBillTo(page)).toContainText(BT2);
      await openFinance(page, J.id); await clickCreateInvoice(page); await settleAfterCreateInvoice(page); await stepShot(page, 7);   // step 7
      expect((await view(s, J.id)).display_number, 'same invoice number').toBe(J.number);
      await openFinance(page, J.id); const { items } = await printPdf(page); expect(blockOf(items, 'b')).toContain(billed ? P2 : N); await stepShot(page, 8);           // step 8
      if (billed) expect(blockOf(items, 'c')).toContain(N); else expect(items.some((i) => /^customer$/i.test(i.str.trim())), 'no Customer block (bills itself)').toBeFalsy();
      await openFinance(page, J.id); const pd = await payWindow(page, [J.number], () => openFinance(page, J.id)); await pickMethod(page, pd); await stepShot(page, 9);   // step 9
      await submitPayment(pd); await page.waitForTimeout(5000); expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '))).not.toMatch(/error|failed|cannot/i);
      expect(Number((await view(s, J.id)).invoice_balance), 'Balance $0.00').toBe(0);
      await tab(page, payTo, 'Payments'); await expect(page.locator('main tbody tr:visible').filter({ hasText: '$100.00' }).first(), 'the $100.00 payment is listed').toBeVisible(); await stepShot(page, 10);   // step 10
      await tab(page, notTo, 'Payments'); expect(await page.locator('main tbody tr:visible').filter({ hasText: '$100.00' }).count(), 'no payment on the old one').toBe(0); await stepShot(page, 11);   // step 11
      await expect(page.locator('main'), 'positive control: the Payments tab loaded').toContainText(/Payment/i);
    });
  }
  test('10000778 · A credit for a returned part on a part sale goes to the Bill To @c10000778', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const { addPart, issueCredit } = await import('../fixtures/parts.js');
    // Part Sale Credits need the invoice CHARGED TO THE ACCOUNT of a customer on payment terms (playbook Z.4: otherwise Issue Credit says
    // "No parts on this invoice are available for credit."). The Bill To's terms apply, so the payer is on Net 30 with room under its limit.
    const B = nm('BT-S10-3 Branch'), P = nm('BT-S10-3 Payer'); const b = await exemptCustomer(s, B);
    const NETX = { shop_supplies_charge: 0, credit_term: 'Net 30', credit_limit: 5000 }; const p = await customer(s, P, null, NETX); await setCustomer(s, p, P, NETX, EXEMPT);
    const PS = await api.partSale(s, b); await billTo(s, PS.id, p); await fixedLine(s, PS.id, '0.00'); const L = (await call(s, '/api/work-orders/lines/' + PS.id)).j?.data?.collection || [];
    // 16 Dec 2026: on a PART SALE a part request stays "Quoted" and is never picked (pick-inventory-parts → "not available to pick", even after Approve);
    // a work order's goes in "In stock" and picks (run62/pickprobe.mjs). So: add the part unpicked, complete, and create the invoice ON SCREEN as the
    // 10 Dec hand run did (crui.mjs) — then the invoice is the app's own and Issue Credit is offered.
    await addPart(s, PS.id, L[0].line_id, 80, false);
    // On a part sale the part goes in "Quoted" with Authorize / Decline buttons on the Parts tab (seen on screen 16 Dec, ev/partsale-1216) — authorize it
    // the tester's way (tick it, Authorize); only then does it count as sold, so the invoice has a part to credit.
    await openJob(page, PS.id, true); await page.getByRole('tab', { name: /^\s*Parts/ }).first().click(); await page.waitForTimeout(3000);
    await page.locator('main thead [role=checkbox], main thead .q-checkbox').first().click(); await page.waitForTimeout(800);
    await page.getByRole('button', { name: /^Authorize$/ }).first().click(); await page.waitForTimeout(4000);
    await expect(page.locator('main tbody [role=status]').filter({ hasText: /In stock/ }).first(), 'the authorized part shows In stock').toBeVisible();
    { const prts = await import('../fixtures/parts.js'); const pk = await call(s, `/api/work-orders/${PS.id}/pick-inventory-parts`, { partRequestIds: [prts.lastPartRequestId] });
      expect(pk.status, 'the authorized part picks: ' + JSON.stringify(pk.j).slice(0, 160)).toBeLessThan(300); }
    if (!/complete/i.test(String((await view(s, PS.id)).status))) await api.completeLines(s, PS.id);   // picking already completes a part sale; completeLines, not makeComplete (that adds a $150 canned line)
    await openJob(page, PS.id, true); await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000);
    await page.locator('button:visible', { hasText: /Create Invoice/i }).first().click(); await page.waitForTimeout(5000);
    { const pw = page.locator('.q-dialog:visible').last(); await pw.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Charge Account/i }).first().click().catch(() => {}); await page.waitForTimeout(1000); }   // 16 Dec (Staging): pick the 'Charge Account' payment method first, else the button stays greyed out
    const charge = page.locator('.q-dialog:visible [data-test-id=button_charge_account]').first(); await expect(charge, 'the payment window offers Charge Account (payer on Net 30)').toBeVisible({ timeout: 15000 }); await charge.click(); await page.waitForTimeout(3000);
    await settleAfterCreateInvoice(page);
    const v = await view(s, PS.id); expect(Number(v.invoice_balance), 'precondition: invoiced for $80.00').toBe(80);
    await openJob(page, PS.id, true); await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await expect(page.locator('main')).toContainText('$80.00'); await stepShot(page, 1);   // step 1
    expect(await issueCredit(page)).not.toMatch(/error|failed|cannot/i); await stepShot(page, 2);                                                                      // step 2
    const credits = async (id: string) => { await tab(page, id, 'Invoices'); return (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((t) => /Credit/i.test(t) && t.includes('80.00')); };
    expect((await credits(p)).length, 'the $80.00 credit is on the payer\'s Invoices tab').toBeGreaterThan(0); await stepShot(page, 3);                               // step 3
    expect(await credits(b), 'no credit on the branch').toHaveLength(0); await expect(page.locator('main'), 'positive control: the tab loaded').toContainText(/Invoice|No data|Memo/i); await stepShot(page, 4);   // step 4
  });
  test('10000784 · A credit on an invoice billed to the payer leaves Sales By Customer as today and never counts against the payer @c10000784', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const { addPart, partsLine, issueCredit } = await import('../fixtures/parts.js');
    const B = nm('BT-S10-8 Branch'), P = nm('BT-S10-8 Payer'); const b = await exemptCustomer(s, B); const p = await exemptCustomer(s, P);
    const w = await workOrder(s, b, 'BT-S10-8 Unit'); await billTo(s, w.id, p); const line = await partsLine(s, w.id, 260, 40); await addPart(s, w.id, line, 40); await completeLines(s, w.id); await api.invoiceWO(s, w.id);
    expect(Number((await view(s, w.id)).invoice_balance), 'precondition: $300.00 ($260.00 + $40.00)').toBe(300);
    const sbc = async () => { await page.goto(`${APP}/reports/sales-by-customer`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
      await page.locator('main').getByText('Customer:', { exact: false }).first().click({ timeout: 6000 }).catch(async () => page.mouse.click(600, 133)); await page.waitForTimeout(2000);
      const f = page.locator('.q-menu:visible input').first(); for (const n of [B, P]) { await f.fill(n).catch(() => {}); await page.waitForTimeout(3000); const o = page.locator('.q-menu:visible').getByText(n, { exact: true }).first(); if (await o.count()) await o.click(); await page.waitForTimeout(800); }
      await page.keyboard.press('Escape'); await page.waitForTimeout(5000); const row = async (n: string) => { const r = page.locator('tbody tr:visible, .q-tr:visible').filter({ hasText: n }).first(); return (await r.count()) ? norm(await r.innerText()) : ''; };
      return { b: await row(B), p: await row(P) }; };
    let r = await sbc(); expect(r.b, 'the branch shows sales of $300.00').toContain('$300.00'); expect(r.p === '' || !/\$[1-9][\d,]*\.\d\d/.test(r.p.replace(/\$0\.00/g, '')), 'the payer has no row, or $0.00').toBeTruthy(); await stepShot(page, 1);   // step 1
    await openJob(page, w.id); await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await expect(page.locator('main')).toContainText('$300.00'); await stepShot(page, 2);   // step 2
    expect(await issueCredit(page)).not.toMatch(/error|failed|cannot/i); await stepShot(page, 3);                                                                      // step 3
    await tab(page, p, 'Invoices'); expect((await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((t) => /Credit/i.test(t) && t.includes('40.00')).length, 'the $40.00 credit on the payer').toBeGreaterThan(0);
    r = await sbc(); expect(r.b, 'still $300.00: credits are not taken off sales').toContain('$300.00'); expect(r.p === '' || !/\$[1-9][\d,]*\.\d\d/.test(r.p.replace(/\$0\.00/g, '')), 'not counted against the payer').toBeTruthy(); await stepShot(page, 4);   // step 4
  });
  test('10001737 · Design: Long names stay inside the Invoices tab cells and the payment toast @c10001737', async ({ s, page }) => {
    const N = `BT-S10-9 NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, L = nm('BT-S10-9 Northern Plains Heavy Truck and Trailer Repair Services West'), Y = nm('BT-S10-9 A&B "Fleet" O\'Neil < 2 > Sons'), O = nm('BT-S10-9 Other Payer');
    const n = await exemptCustomer(s, N); const l = await exemptCustomer(s, L); const y = await exemptCustomer(s, Y); await exemptCustomer(s, O);
    const J1 = await invoicedFor(s, l, n, '210.00'); const J2 = await invoicedFor(s, y, n, '80.00'); const api = await import('../fixtures/api.js'); await api.payFull(s, J2.id);
    await page.setViewportSize({ width: 1440, height: 900 }); await tab(page, n, 'Invoices'); const tog = page.locator('main .q-toggle').filter({ hasText: /Open only/i }).first(); if ((await tog.getAttribute('aria-checked')) !== 'true') { await tog.click(); await page.waitForTimeout(3000); }
    const tab2 = await page.context().newPage(); await openFinance(tab2, J1.id);                                                               // the second browser tab: work order BT-S10-9-1's Finance tab
    const xs = () => page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left)));
    const noSide = () => page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1);
    await page.setViewportSize({ width: 1536, height: 900 }); await page.waitForTimeout(1500); const rows = page.locator('main tbody tr:visible'); await stepShot(page, 1);   // step 1
    expect((await rows.allInnerTexts()).filter((t) => /\d/.test(t)).every((t) => t.includes(J1.number)), 'only BT-S10-9-1 listed').toBeTruthy(); expect(await noSide(), 'every header visible without scrolling sideways').toBeTruthy();
    expect(await overflowing(rows.filter({ hasText: J1.number }).locator('td')), 'the long name stays inside its Customer cell').toEqual([]); const x0 = await xs();
    await tog.click(); await page.waitForTimeout(3500); const r2 = rows.filter({ hasText: J2.number }).first(); await expect(r2).toContainText(Y); await stepShot(page, 2);   // step 2: the symbols as typed
    expect(await overflowing(r2.locator('td'))).toEqual([]); expect(await xs(), 'no header moved').toEqual(x0);
    await tog.click(); await page.waitForTimeout(3500); expect(await heads(page)).toContain('Customer'); expect(await xs()).toEqual(x0); await stepShot(page, 3);      // step 3
    await tick(page, J1.number); const pd = await payWindow(page, [J1.number], async () => { await reloadPage(page); await tick(page, J1.number); }); await expect(pd).toContainText(J1.number); await stepShot(page, 4);   // steps 4–5
    await tab2.bringToFront(); await openFinance(tab2, J1.id); const kb = tab2.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false; await stepShot(page, 6);   // step 6
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await tab2.waitForTimeout(1200); const it = tab2.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await tab2.keyboard.press('Escape'); }
    expect(found).toBeTruthy(); const cd = tab2.locator('.q-dialog:visible').last(); await cd.locator('button', { hasText: /^\s*(Reverse|Yes|Confirm)\s*$/i }).last().click(); await tab2.waitForTimeout(5000); expect((await view(s, J1.id)).status).toMatch(/complete/i);
    await openJob(tab2, J1.id); await expect(woBillTo(tab2)).toContainText(N); expect(norm(await woBillTo(tab2).innerText())).toContain('arrow_drop_down'); await stepShot(page, 7);   // step 7
    await woBillTo(tab2).click(); await tab2.waitForTimeout(1500); await woBillTo(tab2).locator('input').fill(O); await tab2.waitForTimeout(2500); await tab2.locator('.q-menu:visible .q-item').filter({ hasText: O }).first().click(); await tab2.waitForTimeout(2500); await expect(woBillTo(tab2)).toContainText(O); await stepShot(page, 8);   // step 8
    await openFinance(tab2, J1.id); await clickCreateInvoice(tab2); await settleAfterCreateInvoice(tab2); expect((await view(s, J1.id)).status).toMatch(/invoiced/i); await stepShot(page, 9);   // step 9
    await page.bringToFront(); await pickMethod(page, pd); await stepShot(page, 10);                                                                                      // step 10
    await submitPayment(pd); await page.waitForTimeout(3000); const toasts = page.locator('.q-notification:visible'); await expect(toasts.first(), 'an error message shows').toBeVisible(); await stepShot(page, 11);   // step 11
    const t = norm((await toasts.allInnerTexts()).join(' | ')); expect(t, 'not a payment confirmation').not.toMatch(/payment (recorded|created|saved)|success/i); expect(Number((await view(s, J1.id)).invoice_balance), 'the payment is not taken').toBe(210);
    expect(await overflowing(toasts, page.locator('body')), 'every message stays inside its toast and on screen').toEqual([]); await tab2.close();
  });
});

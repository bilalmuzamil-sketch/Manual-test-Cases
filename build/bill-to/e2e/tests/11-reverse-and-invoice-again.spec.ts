// 11 · Reverse and invoice again — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10–12 Dec 2026, run62/s11a.mjs, s11r.mjs, seed11.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 11 — the warning messages
// are quoted verbatim from the manual cases (PAID_SELF, PAID_BY, DEP_APPLIED).
// Not automated yet (see README): 10000793 and 10005340 (returned-part credits — still to write); 10005521 (Skipped, Staging portal).
// TRAPS: a deposit taken BEFORE invoicing is applied to the invoice by Create Invoice; deposits are reversed on the holder's Deposits tab
// (trash icon); "deleting" a payment on the Payments tab asks for a Reason and REVERSES it (the row stays, marked Reversed — QA lead 11 Dec);
// Create Invoice pops "New Customer Payment", which is closed before anything else.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, workOrder, billTo, fixedLine, completeLines, invoiceExact, deposit, payFull, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { clickCreateInvoice, settleAfterCreateInvoice, openCustomer, dlg, woBillTo, norm, hideAccountingHub, reloadPage } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { asUser, go, type RoleKey } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

const PAID_SELF = 'This invoice has been paid, please delete payment before reversing.';
const PAID_BY = (p: string) => `This invoice has been paid by ${p}. Delete the payment before reversing.`;
const DEP_APPLIED = (p: string) => `This invoice has a deposit from ${p} applied. Reverse the payment that applied it before reversing.`;
const INV = "Invoiced. Reverse the invoice to change who's billed.";
async function cust(s: any, name: string, extra: Record<string, unknown> = {}) { const id = await customer(s, name, null, { shop_supplies_charge: 0, ...extra }); await setCustomer(s, id, name, { shop_supplies_charge: 0, ...extra }, EXEMPT); return id; }
/** seed11.mjs `J`: a $100 work order for `cid`, optionally billed to `payer`, a deposit taken BEFORE invoicing, invoiced, then part/full payment. */
async function job(s: any, cid: string, o: { payer?: string; dep?: number; part?: number; paid?: boolean; invoice?: boolean } = {}) {
  const w = await workOrder(s, cid, 'BT-S11 Unit'); if (o.payer) await billTo(s, w.id, o.payer); await fixedLine(s, w.id, '100.00');
  if (o.dep) { await call(s, '/api/work-orders/change-status', { id: w.id, status: 'approved' }); await deposit(s, w.id, o.dep); }
  if (o.invoice !== false) { await completeLines(s, w.id); await invoiceExact(s, w.id, '100.00'); if (o.part) await payFull(s, w.id, o.part); if (o.paid) await payFull(s, w.id); }
  return { id: w.id, number: (await view(s, w.id)).display_number };
}
const bal = (page: Page) => page.locator('main').getByText(/Balance/).first();
async function reverse(page: Page) {
  const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
  for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
  expect(found, 'the invoice menu offers Reverse').toBeTruthy(); await page.waitForTimeout(2000); return dlg(page);
}
/** Confirm a plain Reverse (the Warning window that asks "are you sure" has a Reverse button). */
async function confirmReverse(page: Page) { const d = dlg(page); if (await d.count()) await d.locator('button', { hasText: /^\s*(Reverse|Yes|Confirm)\s*$/i }).last().click().catch(() => {}); await page.waitForTimeout(5000); }
// button labels compared in capitals: the window now shows "Open Payments" / "Close" in title case (15 Dec 2026); capitalisation alone is no difference
const warnButtons = async (d: ReturnType<typeof dlg>) => (await d.locator('button').allInnerTexts()).map(norm).filter(Boolean).map((x) => x.toUpperCase());
const closeDialogs = (page: Page) => settleAfterCreateInvoice(page);
async function tab(page: Page, id: string, t: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await page.waitForTimeout(4000); }
async function hoverTip(page: Page) { await page.mouse.move(5, 300); const bb = (await woBillTo(page).boundingBox())!; await page.mouse.move(bb.x + 40, bb.y + bb.height / 2); await page.waitForTimeout(4500); return norm((await page.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' ')); }
async function pickBT(page: Page, name: string) { await woBillTo(page).click(); await page.waitForTimeout(1800); await woBillTo(page).locator('input').fill(name); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await page.waitForTimeout(2500); }
async function addDeposit(page: Page, amt: string) {
  await page.locator('button:visible', { hasText: 'Add Deposit' }).first().click(); await page.waitForTimeout(2500); const d = dlg(page);
  const a = d.locator('label').filter({ hasText: /Amount/ }).first().locator('input'); await a.fill(amt); await expect(a).toHaveValue(amt);
  await d.locator('label').filter({ hasText: /Payment Method|Method/ }).first().click(); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(800);
  await d.locator('button').filter({ hasText: /^\s*(Record Deposit|Save|Add Deposit)\s*$/ }).last().click(); await page.waitForTimeout(4000);
}
/** Payments tab: the row's menu → Delete → Reason → Reverse (the app reverses the payment). */
async function deletePayment(page: Page, rowText: RegExp | string, reason: string) {
  const pr = page.locator('main tbody tr').filter({ hasText: rowText }).first(); await pr.locator('i').filter({ hasText: /more_vert|delete/ }).last().click(); await page.waitForTimeout(1200);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Delete/ }).first().click().catch(() => {}); await page.waitForTimeout(2000);
  // v26.50.2 (16 Dec): Delete can open a confirm window first and THEN the "Reason *" window whose Reverse stays disabled until a reason is typed —
  // work through up to 3 windows: fill a Reason box when there is one, require the confirm button enabled, click it.
  for (let k = 0; k < 3; k++) {
    const win = page.locator('.q-dialog:visible').last(); if (!(await win.waitFor({ timeout: k ? 6000 : 15000 }).then(() => true).catch(() => false))) break;
    const rs = win.getByRole('textbox', { name: /Reason/ }).first(); if (await rs.count()) { await rs.fill(reason); await page.waitForTimeout(500); }
    const go = win.locator('button').filter({ hasText: /^\s*(Reverse|Delete|Yes|Confirm)\s*$/i }).last(); if (!(await go.count())) break;
    await expect(go).toBeEnabled({ timeout: 10000 }); await go.click(); await page.waitForTimeout(4000); }
  await page.waitForTimeout(2000);
}

test.describe('11 · Reverse and invoice again', () => {

  test('10000786 · Reverse removes the invoice and reopens the work order to Complete @c10000786', async ({ s, page }) => {
    const S1 = nm('BT-S11-1 Solo'), B = nm('BT-S11-1 Branch'), P = nm('BT-S11-1 Payer'); const so = await cust(s, S1); const b = await cust(s, B); const p = await cust(s, P);
    const J1 = await job(s, so), J2 = await job(s, b, { payer: p });
    await tab(page, p, 'Invoices'); await expect(page.locator('main tbody tr').filter({ hasText: J2.number }).first()).toBeVisible(); await stepShot(page, 1);                                         // step 1
    for (const J of [J1, J2]) {                                                                                                                  // steps 2–5
      await openFinance(page, J.id); await expect(page.locator('main')).toContainText(/Invoice/); await reverse(page); await confirmReverse(page);
      expect((await view(s, J.id)).status).toMatch(/complete/i); await reloadPage(page); await page.waitForTimeout(4000); await expect(page.locator('button:visible', { hasText: 'Create Invoice' }).first()).toBeVisible();
    }
    await expect(woBillTo(page)).toContainText(P); await stepShot(page, 6);                                                                                              // step 6
    await tab(page, p, 'Invoices'); await expect(page.locator('main')).not.toContainText(J2.number); await stepShot(page, 7);                                           // step 7
  });

  test('10000787 · After Reverse the Bill To unlocks and invoicing again bills the new payer @c10000787', async ({ s, page }) => {
    const B = nm('BT-S11-2 Branch'), P = nm('BT-S11-2 Payer'), NP = nm('BT-S11-2 New Payer'); const b = await cust(s, B); const p = await cust(s, P, { credit_term: 'Net 30' }); const np = await cust(s, NP, { credit_term: 'Net 15', require_po: true }); void np;
    const J = await job(s, b, { payer: p });
    await openFinance(page, J.id); await expect(page.locator('main')).toContainText('$100.00'); await stepShot(page, 1);                                                 // step 1
    const days = (t: string) => { const m = t.match(/Invoice date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4}).*?Due date:\s*([A-Z][a-z]{2} \d{1,2}, \d{4})/); return m ? Math.round((Date.parse(m[2]) - Date.parse(m[1])) / 864e5) : NaN; };
    let t = norm((await printPdf(page)).text); expect(t).toMatch(new RegExp('BILL TO.*' + P.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))); expect(days(t), "the payer's Net 30").toBe(30); await stepShot(page, 2);   // step 2
    await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {}); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 3);         // step 3
    expect(await hoverTip(page)).toContain(INV); await stepShot(page, 4);                                                                                                // step 4
    await openFinance(page, J.id); await reverse(page); await confirmReverse(page); expect((await view(s, J.id)).status).toMatch(/complete/i); await stepShot(page, 5);   // step 5
    await reloadPage(page); await page.waitForTimeout(4000);
    await woBillTo(page).click(); await page.waitForTimeout(1800); expect(await page.locator('.q-menu:visible .q-item').count(), 'the list opens: unlocked').toBeGreaterThan(0); await stepShot(page, 6);   // step 6
    await woBillTo(page).locator('input').fill(NP); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: NP }).first().click(); await page.waitForTimeout(2500);
    await expect(woBillTo(page)).toContainText(NP); await stepShot(page, 7);                                                                                             // step 7
    await openFinance(page, J.id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await stepShot(page, 8);                            // step 8: refused while Customer PO is empty
    await expect(ci).toBeDisabled(); expect((await view(s, J.id)).status).toMatch(/complete/i);
    const po = page.locator('label').filter({ hasText: /Customer PO/ }).locator('input').first(); await po.fill('BT-S11-2-PO'); await po.press('Tab'); await page.waitForTimeout(2500); await expect(po).toHaveValue('BT-S11-2-PO'); await stepShot(page, 9);   // step 9
    await clickCreateInvoice(page, ci); await closeDialogs(page); await stepShot(page, 10);                                                                // step 10
    const w = await view(s, J.id); expect(w.status).toMatch(/invoiced/i); expect(w.display_number).toBe(J.number);
    t = norm((await printPdf(page)).text); expect(t).toContain(NP); expect(t).toContain('BT-S11-2-PO'); expect(days(t), "the new payer's Net 15").toBe(15); await stepShot(page, 11);   // step 11
  });

  test('10000789 · Reverse on a paid self-billed invoice shows the paid warning and Open Payments @c10000789', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub is live on this site and blocks Reverse on paid invoices; the case is about the Warning window (L0844)
    const S1 = nm('BT-S11-7 Solo'); const so = await cust(s, S1); const J = await job(s, so, { paid: true });
    await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(0); await stepShot(page, 1);                                              // step 1
    const d = await reverse(page); await expect(d).toContainText(PAID_SELF); expect((await warnButtons(d)).map((x) => x.toUpperCase())).toEqual(expect.arrayContaining(['OPEN PAYMENTS', 'CLOSE'])); await stepShot(page, 2);   // step 2
    await d.locator('button').filter({ hasText: /OPEN PAYMENTS/i }).first().click(); await page.waitForTimeout(5000); await stepShot(page, 3);                          // step 3
    expect(page.url()).toContain(so); await expect(page.locator('main tbody tr').filter({ hasText: '$100.00' }).first()).toBeVisible();
  });

  test('10000790 · Reverse on a partly paid bill-to invoice names the payer with Open Payments @c10000790', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub is live on this site and blocks Reverse on paid invoices; the case is about the Warning window (L0844)
    const B = nm('BT-S11-3 Branch'), P = nm('BT-S11-3 Payer'); const b = await cust(s, B); const p = await cust(s, P); const J = await job(s, b, { payer: p, part: 40 });
    await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(60); await stepShot(page, 1);                                             // step 1
    let d = await reverse(page); await expect(d).toContainText(PAID_BY(P)); expect((await warnButtons(d)).map((x) => x.toUpperCase())).toEqual(expect.arrayContaining(['OPEN PAYMENTS', 'CLOSE'])); await stepShot(page, 2);   // step 2
    await d.locator('button').filter({ hasText: /^\s*CLOSE\s*$/i }).first().click(); await page.waitForTimeout(1500); expect((await view(s, J.id)).status).toMatch(/invoiced/i); await stepShot(page, 3);   // step 3
    d = await reverse(page); await expect(d).toContainText(PAID_BY(P)); await stepShot(page, 4);                                                                         // step 4
    await d.locator('button').filter({ hasText: /OPEN PAYMENTS/i }).first().click(); await page.waitForTimeout(5000); expect(page.url()).toContain(p); await expect(page.locator('main tbody tr').filter({ hasText: '40.00' }).first()).toBeVisible(); await stepShot(page, 5);   // step 5
    await deletePayment(page, /40\.00/, 'ZZAUTOTEST Bill To 10000790'); await expect(page.locator('main tbody tr').filter({ hasText: /40\.00/ }).first()).toContainText(/Reversed/i); await stepShot(page, 6);   // step 6
    await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(100); await stepShot(page, 7);                                            // step 7
    await reverse(page); await confirmReverse(page); expect((await view(s, J.id)).status).toMatch(/complete/i); await stepShot(page, 8);                                // step 8
  });

  test('10000791 · A deposit under the wrong payer is reversed and taken again under the new one @c10000791', async ({ s, page }) => {
    const B = nm('BT-S11-4 Branch'), WP = nm('BT-S11-4 Wrong Payer'), RP = nm('BT-S11-4 Right Payer'); const b = await cust(s, B); const wp = await cust(s, WP); const rp = await cust(s, RP);
    const J = await job(s, b, { payer: wp, dep: 10, invoice: false });
    await openFinance(page, J.id); await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {}); await expect(page.locator('body')).toContainText(B); await stepShot(page, 1);   // step 1
    await expect(woBillTo(page)).toContainText(WP); await stepShot(page, 2);                                                                                             // step 2
    expect(await hoverTip(page)).toContain(`This work order has a $10.00 deposit from ${WP}. Reverse it, change the Bill To, then take the deposit again under the new Bill To.`); await stepShot(page, 3);   // step 3
    await openFinance(page, J.id); await expect(page.locator('main')).toContainText('$10.00'); await stepShot(page, 4);                                                  // step 4
    await tab(page, wp, 'Deposits'); const drow = page.locator('main tbody tr').filter({ hasText: '$10.00' }).first(); await stepShot(page, 5);                         // step 5 (on the holder's Deposits tab)
    await drow.locator('i, button').filter({ hasText: /delete/ }).last().click(); await page.waitForTimeout(2500); await dlg(page).locator('button').filter({ hasText: /Reverse|Confirm|Yes/ }).last().click(); await page.waitForTimeout(4000);
    await expect(page.locator('main tbody tr').filter({ hasText: '$10.00' }).filter({ hasNotText: /revers/i }), 'the deposit is reversed (no open $10.00 deposit left; a reversed one may leave the default list)').toHaveCount(0);
    await openFinance(page, J.id); await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {});
    await woBillTo(page).click(); await page.waitForTimeout(1800); expect(await page.locator('.q-menu:visible .q-item').count(), 'unlocked').toBeGreaterThan(0); await page.keyboard.press('Escape'); await stepShot(page, 6);   // step 6
    await pickBT(page, RP); await expect(woBillTo(page)).toContainText(RP); await stepShot(page, 7);                                                                     // step 7
    await openFinance(page, J.id); await addDeposit(page, '10.00'); await expect(page.locator('main')).toContainText('$10.00'); await stepShot(page, 8);                 // steps 8–11
    await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {});
    expect(await hoverTip(page)).toContain(`This work order has a $10.00 deposit from ${RP}. Reverse it, change the Bill To, then take the deposit again under the new Bill To.`); await stepShot(page, 12);   // step 12
    await tab(page, rp, 'Deposits'); await expect(page.locator('main tbody tr').filter({ hasText: '$10.00' }).filter({ hasNotText: /revers/i }).first()).toBeVisible(); await stepShot(page, 13);   // step 13
  });

  for (const [id, k, kind] of [['10000792', 'S11-5', 'deposit'], ['10005481', 'S11-12', 'deposit+payment']] as const) {
    test(`${id} · Reverse with ${kind === 'deposit' ? 'only a deposit applied warns' : 'a deposit and a payment applied shows the paid warning'} and opens the payer Payments @c${id}`, async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub is live on this site and blocks Reverse on paid invoices; the case is about the Warning window (L0844)
      const B = nm(`BT-${k} Branch`), P = nm(`BT-${k} Payer`); const b = await cust(s, B); const p = await cust(s, P);
      const J = await job(s, b, kind === 'deposit' ? { payer: p, dep: 30 } : { payer: p, dep: 30, part: 20 });
      await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(kind === 'deposit' ? 70 : 50); await stepShot(page, 1);                  // step 1
      let d = await reverse(page); await stepShot(page, 2);                                                                                                              // step 2
      if (kind === 'deposit') await expect(d).toContainText(DEP_APPLIED(P)); else { await expect(d).toContainText(PAID_BY(P)); await expect(d).not.toContainText(`This invoice has a deposit from ${P} applied.`); }
      const btns = await warnButtons(d); expect(btns).toEqual(expect.arrayContaining(['OPEN PAYMENTS', 'CLOSE'])); expect(btns).not.toContain('OPEN DEPOSITS');
      if (kind === 'deposit') {
        await d.locator('button').filter({ hasText: /^\s*close\s*$/i }).first().click();   // textContent is "Close"; CSS shows it in capitals await page.waitForTimeout(1500); expect((await view(s, J.id)).status).toMatch(/invoiced/i); await stepShot(page, 3);   // step 3
        d = await reverse(page); await expect(d).toContainText(DEP_APPLIED(P)); await stepShot(page, 4);                                                                   // step 4
      }
      await d.locator('button').filter({ hasText: /OPEN PAYMENTS/i }).first().click(); await page.waitForTimeout(5000); await stepShot(page, 5);                         // step 5 / 3
      expect(page.url()).toContain(p); await expect(page.locator('main tbody tr:visible').first()).toBeVisible();
      if (kind !== 'deposit') await expect(page.locator('main tbody tr').filter({ hasText: '20.00' }).first()).toBeVisible();
    });
  }

  test('10005909 · Deleting the payment that applied a deposit keeps the deposit on the payer @c10005909', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub blocks Reverse on paid invoices on this site (L0844)
    const B = nm('BT-S11-14 Branch'), P = nm('BT-S11-14 Payer'); const b = await cust(s, B); const p = await cust(s, P); const J = await job(s, b, { payer: p, dep: 30 });
    await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(70); await stepShot(page, 1);                                             // step 1
    const d = await reverse(page); await expect(d).toContainText(DEP_APPLIED(P)); expect(await warnButtons(d)).toEqual(expect.arrayContaining(['OPEN PAYMENTS', 'CLOSE'])); await stepShot(page, 2);   // step 2
    await d.locator('button').filter({ hasText: /OPEN PAYMENTS/i }).first().click(); await page.waitForTimeout(5000); expect(page.url()).toContain(p); await stepShot(page, 3);   // step 3
    const rowsBefore = await page.locator('main tbody tr').count(); expect(rowsBefore).toBeGreaterThan(0);
    // v26.50.2: the payment that applied the $30 deposit lists with Amount $0.00 (no cash) — the payer's only payment row, so it is picked by type, not amount.
    const payRow = /payment/i; const before = await page.locator('main tbody tr:visible').filter({ hasText: payRow }).filter({ hasNotText: /Reversed/i }).count(); expect(before).toBeGreaterThan(0);
    await deletePayment(page, payRow, 'ZZAUTOTEST Bill To 10005909'); await stepShot(page, 4);                                                                           // step 4
    await reloadPage(page); await page.waitForTimeout(5000);
    await expect(page.locator('main tbody tr:visible').filter({ hasText: payRow }).filter({ hasNotText: /Reversed/i })).toHaveCount(before - 1);
    await tab(page, p, 'Deposits'); await expect(page.locator('main tbody tr').filter({ hasText: J.number }).first()).toContainText('$30.00'); await stepShot(page, 5);  // step 5
    await openFinance(page, J.id); expect(Number((await view(s, J.id)).invoice_balance)).toBe(100); await stepShot(page, 6);                                            // step 6
    await reverse(page); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Warning/ }).filter({ hasText: /paid|deposit/ })).toHaveCount(0); await stepShot(page, 7);   // step 7
    await confirmReverse(page); expect((await view(s, J.id)).status).toMatch(/complete/i);
  });

  // ---- restricted roles: the warning offers only CLOSE ----
  const roleCases: [string, RoleKey, string, 'paid' | 'deposit'][] = [['10005181', 'noapar', 'S11-8', 'paid'], ['10005182', 'nocustview', 'S11-9', 'paid'], ['10005480', 'noapar', 'S11-11', 'deposit']];
  for (const [id, who, k, kind] of roleCases) {
    test(`${id} · As a user without the right (${who}) the Reverse warning offers only Close @c${id}`, async ({ s }) => {
      const B = nm(`BT-${k} Branch`), P = nm(`BT-${k} Payer`); const b = await cust(s, B); const p = await cust(s, P);
      const J = await job(s, b, kind === 'paid' ? { payer: p, part: 40 } : { payer: p, dep: 30 });
      await asUser(s, who, async (q) => {
        await hideAccountingHub(q);   // browser-only (L0844)
        await go(q, `/workorders/${J.id}`); await q.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await q.waitForTimeout(5000);     // step 1
        await expect(q.locator('main')).toContainText(kind === 'paid' ? '$60.00' : '$70.00');
        const d = await reverse(q); await expect(d).toContainText(kind === 'paid' ? PAID_BY(P) : DEP_APPLIED(P));                               // step 2
        const btns = (await warnButtons(d)).map((x) => x.toUpperCase()); expect(btns).toContain('CLOSE'); expect(btns).not.toContain('OPEN PAYMENTS'); expect(btns).not.toContain('OPEN DEPOSITS');
        if (kind === 'deposit') { await d.locator('button').filter({ hasText: /^\s*CLOSE\s*$/i }).first().click(); await q.waitForTimeout(1500); }   // step 3
      });
      expect((await view(s, J.id)).status).toMatch(/invoiced/i);
    });
  }
  // ---- credits (fixtures/parts.ts): a $100.00 invoice = $80.00 labour + a $20.00 part; the part's credit is issued on screen ----
  async function creditedJob(s: any, k: string) { const api = await import('../fixtures/api.js'); const { addPart, partsLine, issueCredit } = await import('../fixtures/parts.js');
    const B = nm(`BT-${k} Branch`), P = nm(`BT-${k} Payer`); const b = await cust(s, B); const p = await cust(s, P); const w = await workOrder(s, b, `BT-${k} Unit`); await billTo(s, w.id, p);
    const line = await partsLine(s, w.id, 80, 20); await addPart(s, w.id, line, 20); await completeLines(s, w.id); await api.invoiceWO(s, w.id); return { B, P, b, p, id: w.id, number: (await view(s, w.id)).display_number, issue: issueCredit }; }
  // the payer's Invoices tab has an "Open only" switch, ON by default: a credit that has been USED is fully applied and hidden until it is switched off
  async function creditRows(page: Page, payerId: string) { await tab(page, payerId, 'Invoices'); const oo = page.getByRole('switch', { name: 'Open only' }).first();
    if (await oo.count() && (await oo.getAttribute('aria-checked')) === 'true') { await oo.click(); await page.waitForTimeout(3000); } return (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((t) => /Credit/i.test(t) && t.includes('20.00')); }

  test('10000793 · Reverse is refused once a credit issued from the invoice has been used @c10000793', async ({ s, page }) => {
    const J = await creditedJob(s, 'S11-6'); await openFinance(page, J.id); expect(await J.issue(page)).not.toMatch(/error|failed/i);
    const J2 = await job(s, J.p, {});                                                                                                          // the payer's second invoice ($100.00, any customer)
    // 19 Dec 2026 (proof headed3-11): Staging answered "could not load" on the Invoices tab; the page guard reloaded the page, which dropped the
    // ticks and the payment window (same as 10 10000780). If the window has not opened with the invoice, the ticks and New Payment are done ONCE more.
    for (let a = 0; ; a++) {
      await tab(page, J.p, 'Invoices'); for (const f of [(t: string) => /Credit/i.test(t) && t.includes('20.00'), (t: string) => t.includes(J2.number)]) { const rows = page.locator('main tbody tr:visible'); const n = await rows.count();   // use the credit: tick the CREDIT row and the invoice row → New Payment
        for (let i = 0; i < n; i++) { if (f(norm(await rows.nth(i).innerText()))) { await rows.nth(i).hover().catch(() => {}); await rows.nth(i).locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1000); break; } } }
      await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000);
      if (a >= 1 || await dlg(page).locator('tbody tr').filter({ hasText: J2.number }).count()) break;
      console.log('New Payment: the window did not open with the invoice (the page was reloaded?) — ticking again and clicking once more');
    }
    const d = dlg(page);
    const row = d.locator('tbody tr').filter({ hasText: J2.number }).first(); const box = row.locator('input').last(); await box.fill('20.00'); await box.press('Tab');
    await d.locator('input[aria-label="Payment method"]').click({ force: true }).catch(() => {}); await page.waitForTimeout(1000); await page.locator('.q-menu:visible .q-item').first().click().catch(() => {});
    await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Pay)/i }).last().click(); await page.waitForTimeout(5000);
    await openFinance(page, J.id); await expect(page.locator('main')).toContainText(/INV-/); expect((await creditRows(page, J.p)).length, 'the $20.00 credit is listed').toBeGreaterThan(0); await stepShot(page, 1);   // step 1
    await openFinance(page, J.id); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let offered = false; await stepShot(page, 2);                    // step 2
    for (let i = 0; i < await kb.count() && !offered; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { offered = true; const blocked = /blocked|disabled/i.test((await it.getAttribute('class')) || '') || (await it.getAttribute('aria-disabled')) === 'true'; if (!blocked) await it.click().catch(() => {}); } else await page.keyboard.press('Escape'); }
    await page.waitForTimeout(2000); const msg = norm((await page.locator('.q-notification:visible, .q-dialog:visible').allInnerTexts()).join(' | ')); test.info().annotations.push({ type: 'message shown', description: msg.slice(0, 300) });
    for (let i = 0; i < 2; i++) { const yes = page.locator('.q-dialog:visible button').filter({ hasText: /^\s*(Yes|Reverse|Confirm)\s*$/i }).last(); if (await yes.count()) { await yes.click().catch(() => {}); await page.waitForTimeout(3000); } }
    await reloadPage(page); await page.waitForTimeout(5000); expect((await view(s, J.id)).status, 'still Invoiced: Reverse refused').toMatch(/invoiced/i); await openFinance(page, J.id); await expect(page.locator('main')).toContainText(/INV-/); await stepShot(page, 3);   // step 3
  });

  // PRD v38 (20 Dec 2026) S11-R5b: on an Organization with AccountingHub live, AccountingHub's message shows instead of M6 or M7.
  // TRAPS: (1) NEVER call hideAccountingHub() here — every other Reverse test hides it to reach M6/M7; this one needs it ON.
  // (2) The message sits on the invoice menu's "Reverse" item (qb1, 14 Dec, L0842), so reverse() (which wants an item reading exactly
  // "Reverse") cannot be used. (3) Positive control: the app's own question to AccountingHub (/api/accounting-restrictions/…) must be
  // seen answering for this invoice, and the menu must offer a Reverse item at all, before "no M6/M7 window" means anything.
  test('10007759 · AccountingHub live: Reverse on a paid invoice shows AccountingHub\'s message @c10007759', async ({ s, page }) => {
    const MSG = 'This action is blocked because this transaction is linked to other accounting activity.';
    const asked: string[] = []; page.on('response', (r) => { if (/\/api\/accounting-restrictions\//.test(r.url())) asked.push(`${r.status()} ${r.url().split('/api/')[1]}`); });
    async function blockedReverse(J: { id: string }, banned: string) {
      await openFinance(page, J.id); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let txt = '';
      for (let i = 0; i < await kb.count() && !txt; i++) { await kb.nth(i).click(); await page.waitForTimeout(2500); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Reverse/ });
        if (await it.count()) txt = norm(await it.first().innerText()); else await page.keyboard.press('Escape'); }
      expect(txt, 'the invoice menu offers a Reverse item (positive control)').toMatch(/Reverse/);
      return txt;
    }
    async function afterClick(J: { id: string }, banned: string, n: number) {
      await page.locator('.q-menu:visible .q-item').filter({ hasText: /Reverse/ }).first().click({ force: true }).catch(() => {}); await page.waitForTimeout(2500);
      await expect(page.locator('body'), 'no M6/M7 Warning window').not.toContainText(banned);
      await page.keyboard.press('Escape'); expect((await view(s, J.id)).status).toMatch(/invoiced/i);
    }
    const B1 = nm('BT-S11-20 Branch'), P1 = nm('BT-S11-20 Payer'), B2 = nm('BT-S11-21 Branch'), P2 = nm('BT-S11-21 Payer'), SELF = nm('BT-S11-22 Self');
    const b1 = await cust(s, B1), p1 = await cust(s, P1), b2 = await cust(s, B2), p2 = await cust(s, P2), me = await cust(s, SELF);
    const J1 = await job(s, b1, { payer: p1, part: 40 }), J2 = await job(s, b2, { payer: p2, dep: 20 }), J3 = await job(s, me, { part: 40 });
    await openFinance(page, J1.id); expect(Number((await view(s, J1.id)).invoice_balance)).toBe(60); await stepShot(page, 1);                                            // step 1
    let t = await blockedReverse(J1, PAID_BY(P1)); await stepShot(page, 2); expect(t).toContain(MSG); await afterClick(J1, PAID_BY(P1), 2);                         // step 2
    await openFinance(page, J2.id); await expect(page.locator('main')).toContainText('20.00'); await stepShot(page, 3);                                                  // step 3
    t = await blockedReverse(J2, DEP_APPLIED(P2)); await stepShot(page, 4); expect(t).toContain(MSG); await afterClick(J2, DEP_APPLIED(P2), 4);                       // step 4
    await openFinance(page, J3.id); expect(Number((await view(s, J3.id)).invoice_balance)).toBe(60); await stepShot(page, 5);                                            // step 5
    t = await blockedReverse(J3, PAID_SELF); await stepShot(page, 6); expect(t).toContain(MSG); await afterClick(J3, PAID_SELF, 6);                                   // step 6
    expect(asked.length, `the app asked AccountingHub about Reverse: ${asked.join(' | ')}`).toBeGreaterThan(0);
    console.log('S11R5B', JSON.stringify({ jobs: [J1.number, J2.number, J3.number], asked }));
  });

  test('10005340 · Reverse removes an invoice whose credit was never used, and voids the credit @c10005340', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub on this site blocks Reverse once accounting activity is linked; the case is about the product's own rule (L0844)
    const J = await creditedJob(s, 'S11-10'); await openFinance(page, J.id); expect(await J.issue(page)).not.toMatch(/error|failed/i);
    expect((await creditRows(page, J.p)).length, 'the $20.00 credit is available').toBeGreaterThan(0); await stepShot(page, 1);                                         // step 1
    await openFinance(page, J.id); await expect(page.locator('main')).toContainText(/INV-/); await stepShot(page, 2);                                                   // step 2
    const d = await reverse(page); await confirmReverse(page); void d; expect((await view(s, J.id)).status, 'Complete').toMatch(/complete/i); await stepShot(page, 3);    // step 3
    await tab(page, J.p, 'Invoices'); const rows = (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((t) => /Credit/i.test(t) && t.includes('20.00')); await stepShot(page, 4);   // step 4
    expect(rows.every((t) => /void/i.test(t)), 'the credit is voided or gone').toBeTruthy();
  });
});

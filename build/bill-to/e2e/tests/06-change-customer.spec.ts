// 06 · Change Customer with a Bill To — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–12 Dec 2026, run62/s06.mjs, p190_v32_internal.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Stories 6 and 11 — quoted in the
// manual case. Rule under test (S6-R1): "If the Bill To was the old customer or the old customer's saved default, it follows to the new customer's
// saved default, else the new customer." A hand-picked Bill To stays.
// TRAPS encoded below:
//  - The Change Customer two-arrow button is invisible (opacity 0) until the card is hovered; it is ABSENT on an invoiced job.
//  - Create Invoice pops a "New Customer Payment" window; it is closed before the PDF is printed.
//  - The invoice PDF is read from the network response (fixtures/pdf.ts). Block headings are upper-case in the PDF ("BILL TO", "CUSTOMER").
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, customerBody, contact, asset, workOrder, partSale, billTo, approve, makeComplete, invoiceWO, deposit, view, call, nm } from '../fixtures/api.js';
import { settleAfterCreateInvoice, openCustomer, openJob, dlg, woBillTo, norm } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import type { Page } from 'playwright/test';

const BT = woBillTo;
const body = (q: Page) => q.locator('body');
const changeBtn = (q: Page) => q.locator('[data-test-id=customer_card_change_action]').first();
const esc = (t: string) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
async function hoverCard(q: Page, name: string) { await q.locator(`text=${name}`).first().hover(); await q.waitForTimeout(800); }
/** Open Change Customer, pick the new customer (and its asset if asked) — or only a contact. Returns the window. */
async function startChange(q: Page, oldName: string, newName: string | null, contactOnly?: string) {
  await hoverCard(q, oldName); await changeBtn(q).click(); await q.waitForTimeout(2500); const d = dlg(q); await expect(d).toBeVisible();
  if (contactOnly) { await expect(d.locator('label').filter({ hasText: /Customer/ }).first()).toContainText(oldName);                     // the picker opens with the old customer picked
    const cf = d.locator('label').filter({ hasText: /Contact/ }).first(); await cf.click(); await q.waitForTimeout(2000); await q.locator('.q-menu:visible .q-item').filter({ hasText: contactOnly }).first().click(); await q.waitForTimeout(1500);
    await expect(cf).toContainText(contactOnly); return d; }
  const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await q.waitForTimeout(1500); await cf.locator('input').fill(newName!); await q.waitForTimeout(2500);
  await q.locator('.q-menu:visible .q-item').filter({ hasText: newName! }).first().click(); await q.waitForTimeout(2000);
  const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await q.waitForTimeout(2000); const o = q.locator('.q-menu:visible .q-item').first(); if (await o.count()) { await o.click(); await q.waitForTimeout(1500); } else await q.keyboard.press('Escape'); }
  await expect(cf).toContainText(newName!); return d;
}
/** Update Customer (+ any confirmation). Returns the toasts seen. */
async function finish(q: Page, d: ReturnType<typeof dlg>) {
  await d.getByRole('button', { name: /update customer|save|confirm/i }).last().click(); await q.waitForTimeout(1500); const seen: string[] = [];
  seen.push(norm((await q.locator('.q-notification:visible').allInnerTexts().catch(() => [])).join(' | '))); await q.waitForTimeout(2500);
  for (let i = 0; i < 2; i++) { const cfm = q.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await cfm.count()) { await cfm.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await q.waitForTimeout(3000); seen.push(norm((await q.locator('.q-notification:visible').allInnerTexts().catch(() => [])).join(' | '))); } }
  if (await q.locator('.q-dialog:visible').count()) { await q.keyboard.press('Escape'); await q.waitForTimeout(800); }
  return seen.filter(Boolean).join(' | ');
}
async function reverseOnFinance(q: Page) {
  await q.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await q.waitForTimeout(4000);
  const kb = q.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
  for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await q.waitForTimeout(1200); const it = q.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await q.keyboard.press('Escape'); }
  expect(found, 'the invoice menu offers Reverse').toBeTruthy(); const d = dlg(q); await expect(d).toBeVisible();                            // a window asks to confirm
  await d.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await q.waitForTimeout(5000); await q.reload({ waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000);
}
async function createInvoice(q: Page, id: string) {
  await openFinance(q, id); await q.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await q.waitForTimeout(6000);
  await settleAfterCreateInvoice(q);
}

test.describe('06 · Change Customer with a Bill To', () => {

  // Simple moves: [case, n, old default?, picked?, new default?, expected Bill To after]
  const simple: [string, string, string][] = [
    ['10000719', 'S6-1', 'self-billed → new customer with a default ⇒ the new default'],
    ['10000721', 'S6-2', 'old default → new customer with a default ⇒ the new default'],
    ['10000723', 'S6-3', 'picked on purpose → stays'],
    ['10005318', 'S6-10', 'self-billed → new customer with no default ⇒ This customer'],
    ['10005319', 'S6-11', 'old default → new customer with no default ⇒ This customer'],
    ['10005320', 'S6-12', 'changing to the customer that was the picked Bill To ⇒ This customer'],
  ];
  for (const [id, k, what] of simple) {
    test(`${id} · Change Customer: ${what} @c${id}`, async ({ s, page }) => {
      const OLD = nm(`BT-${k} Old`); let NEW = '', before: string | RegExp = /This customer/i, after: string | RegExp = /This customer/i; let oid = '', jobPayer: string | null = null;
      if (k === 'S6-1') { const dp = nm('BT-S6-1 Default Payer'); NEW = nm('BT-S6-1 New With Default'); await customer(s, NEW, await customer(s, dp)); oid = await customer(s, OLD); after = dp; }
      if (k === 'S6-2') { const op = nm('BT-S6-2 Old Payer'), np = nm('BT-S6-2 New Payer'); NEW = nm('BT-S6-2 New With Default'); oid = await customer(s, OLD, await customer(s, op)); await customer(s, NEW, await customer(s, np)); before = op; after = np; }
      if (k === 'S6-3') { const pp = nm('BT-S6-3 Picked Payer'), dp = nm('BT-S6-3 Default Payer'); NEW = nm('BT-S6-3 New With Default'); oid = await customer(s, OLD); jobPayer = await customer(s, pp); await customer(s, NEW, await customer(s, dp)); before = pp; after = pp; }
      if (k === 'S6-10') { NEW = nm('BT-S6-10 New Self'); oid = await customer(s, OLD); await customer(s, NEW); }
      if (k === 'S6-11') { const op = nm('BT-S6-11 Old Payer'); NEW = nm('BT-S6-11 New Self'); oid = await customer(s, OLD, await customer(s, op)); await customer(s, NEW); before = op; }
      if (k === 'S6-12') { NEW = nm('BT-S6-12 Second Pick'); oid = await customer(s, OLD); jobPayer = await customer(s, NEW); before = NEW; }
      const nid = (await call(s, '/api/customers?pagination%5BrowsPerPage%5D=5&search=' + encodeURIComponent(NEW))).j?.data?.collection?.find((x: any) => x.name === NEW)?.id; if (nid) await asset(s, nid, `BT-${k} New Unit`);
      const W = await workOrder(s, oid, `BT-${k} Unit`); if (jobPayer) await billTo(s, W.id, jobPayer);
      await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await stepShot(page, 1);                                                               // step 1
      await expect(BT(page)).toContainText(before); await stepShot(page, 2);                                                                                           // step 2
      const d = await startChange(page, OLD, NEW); await stepShot(page, 3);                                                                                            // steps 3–4
      expect(await finish(page, d), 'no error').not.toMatch(/error|refused|cannot/i); await stepShot(page, 5);                                                         // step 5
      await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(after);
      if (typeof after !== 'string') { const w = await view(s, W.id); expect(w.bill_to_company_name ?? NEW).toBe(NEW); }
    });
  }

  for (const [id, k, kind] of [['10005174', 'S6-9', 'default'], ['10005323', 'S6-15', 'picked']] as const) {
    test(`${id} · Change Customer on a part sale ${kind === 'default' ? 'moves a default Bill To to the new default' : 'keeps a Bill To picked on purpose'} @c${id}`, async ({ s, page }) => {
      const OLD = nm(`BT-${k} Old`), NEW = nm(`BT-${k} New`), NP = nm(`BT-${k} New Payer`); const nid = await customer(s, NEW, await customer(s, NP)); await asset(s, nid, `BT-${k} New Unit`);   // with an asset + contact, as seed06 made it (the picker lists customers with a contact)
      let oid: string, before: string, after: string, picked: string | null = null;
      if (kind === 'default') { const OP = nm('BT-S6-9 Old Payer'); oid = await customer(s, OLD, await customer(s, OP)); before = OP; after = NP; }
      else { const PP = nm('BT-S6-15 Picked Payer'); oid = await customer(s, OLD); picked = await customer(s, PP); before = PP; after = PP; }
      const PS = await partSale(s, oid); if (picked) await billTo(s, PS.id, picked);   // a default Bill To comes from the saved default when the part sale is made
      await openJob(page, PS.id, true); await expect(body(page)).toContainText(OLD); await stepShot(page, 1);                                                       // step 1
      await expect(BT(page)).toContainText(before); await stepShot(page, 2);                                                                                           // step 2
      const d = await startChange(page, OLD, NEW); expect(await finish(page, d)).not.toMatch(/error|refused|cannot/i); await stepShot(page, 3);                       // steps 3–5
      await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(after); if (kind === 'picked') await expect(BT(page)).not.toContainText(NP);
    });
  }

  test('10000725 · With a deposit held, Change Customer goes through when the Bill To stays @c10000725', async ({ s, page }) => {
    const OLD = nm('BT-S6-4 Old'), PP = nm('BT-S6-4 Picked Payer'), NEW = nm('BT-S6-4 New'); const oid = await customer(s, OLD); const pp = await customer(s, PP); const nid = await customer(s, NEW); await asset(s, nid, 'BT-S6-4 New Unit');
    const W = await workOrder(s, oid, 'BT-S6-4 Unit'); await billTo(s, W.id, pp); await approve(s, W.id); await deposit(s, W.id, 10);
    await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(PP); expect(norm(await BT(page).innerText())).not.toContain('arrow_drop_down'); await hoverCard(page, OLD); await expect(changeBtn(page)).toBeEnabled(); await stepShot(page, 2);   // step 2
    const d = await startChange(page, OLD, NEW); expect(await finish(page, d)).not.toMatch(/error|refused|cannot/i); await stepShot(page, 3);                         // steps 3–5
    await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(PP);
    await openCustomer(page, pp); await expect(page.locator('main')).toContainText(PP); await stepShot(page, 6);                                                     // step 6
    await page.locator('.q-tab', { hasText: /Deposits/ }).first().click(); await page.waitForTimeout(4000); await expect(page.locator('main tbody tr').filter({ hasText: '$10.00' }).first()).toBeVisible(); await stepShot(page, 7);   // step 7
  });

  test('10005173 · With a deposit held, a contact-only Change Customer goes through @c10005173', async ({ s, page }) => {
    const OLD = nm('BT-S6-8 Old'); const oid = await customer(s, OLD); const c1 = await contact(s, oid, 'BT-S6-8', 'Contact 1'); await contact(s, oid, 'BT-S6-8', 'Contact 2');
    const W = await workOrder(s, oid, 'BT-S6-8 Unit'); await call(s, '/api/work-orders/change-contact', { work_order_id: W.id, contact_id: c1 }); await approve(s, W.id); await deposit(s, W.id, 10);
    await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await stepShot(page, 1);                                                                 // step 1
    await expect(body(page)).toContainText('BT-S6-8 Contact 1'); await expect(BT(page)).toContainText(/This customer/i); await hoverCard(page, OLD); await expect(changeBtn(page)).toBeEnabled(); await stepShot(page, 2);   // step 2
    const d = await startChange(page, OLD, null, 'BT-S6-8 Contact 2'); await stepShot(page, 3);                                                                     // steps 3–4
    expect(await finish(page, d), 'no error').not.toMatch(/error|refused|cannot/i); await stepShot(page, 5);                                                         // step 5
    await expect(body(page)).toContainText('BT-S6-8 Contact 2'); await expect(BT(page)).toContainText(/This customer/i);
  });

  test('10005321 · With a deposit held, Change Customer is refused when the Bill To would change @c10005321', async ({ s, page }) => {
    const OLD = nm('BT-S6-13 Old'), NEW = nm('BT-S6-13 New'); const oid = await customer(s, OLD); const nid = await customer(s, NEW); await asset(s, nid, 'BT-S6-13 New Unit');
    const W = await workOrder(s, oid, 'BT-S6-13 Unit'); await approve(s, W.id); await deposit(s, W.id, 10);
    await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(/This customer/i); await hoverCard(page, OLD); await expect(changeBtn(page)).toBeEnabled(); await stepShot(page, 2);         // step 2
    const d = await startChange(page, OLD, NEW); const t = await finish(page, d); await stepShot(page, 3);                                                          // steps 3–5
    expect(t, 'refused with an error message').not.toBe(''); const w = await view(s, W.id); expect(w.company_name, 'still the old customer').toBe(OLD);
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500); await expect(body(page)).toContainText(OLD); await expect(BT(page)).toContainText(/This customer/i);
  });

  test('10005955 · With a deposit held, Change Customer to an internal customer is refused @c10005955', async ({ s, page }) => {
    const OLD = nm('BT-S6-30 Old'), PAY = nm('BT-S6-30 Payer'), INT = nm('BT-S6-30 Internal'); const oid = await customer(s, OLD); const pid = await customer(s, PAY); const iid = await customer(s, INT);
    for (const c of [pid, iid]) await contact(s, c);
    const r = await call(s, '/api/customers/change', { ...customerBody(INT), id: iid, tax: { id: null, isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false }, internal: true, default_internal_category_key: null });
    expect(r.status, 'precondition: an internal customer (needs "Internal Work Orders" on in Settings › Work Orders)').toBeLessThan(300);
    await asset(s, iid, 'BT-S6-30 Internal Unit');
    const W = await workOrder(s, oid, 'BT-S6-30 Unit'); await billTo(s, W.id, pid); await approve(s, W.id); await deposit(s, W.id, 10);
    await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await expect(BT(page)).toContainText(PAY); await stepShot(page, 1);                     // step 1
    const d = await startChange(page, OLD, INT); await stepShot(page, 2);                                                                                            // steps 2–3
    const t = await finish(page, d); expect(t, 'refused with an error message').not.toBe(''); await stepShot(page, 4);                                              // step 4
    expect((await view(s, W.id)).company_name).toBe(OLD); await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500); await expect(body(page)).toContainText(OLD); await expect(BT(page)).toContainText(PAY);
  });

  // Invoiced: reverse, Change Customer, invoice again — [case, k, setup, Bill To before, Bill To after, PDF Bill To, PDF Customer (null = no block)]
  for (const [id, k] of [['10000722', 'S6-7'], ['10000727', 'S6-16'], ['10000728', 'S6-6'], ['10005322', 'S6-14']] as const) {
    test(`${id} · Invoiced work order: reverse, Change Customer, invoice again (${k}) @c${id}`, async ({ s, page }) => {
      const OLD = nm(`BT-${k} Old`); let NEW: string, before: string | RegExp, after: string | RegExp, pdfBill: string, pdfCust: string | null; let oid: string, jobPayer: string | null = null;
      if (k === 'S6-7') { const OP = nm('BT-S6-7 Old Payer'), NP = nm('BT-S6-7 New Payer'); NEW = nm('BT-S6-7 New'); oid = await customer(s, OLD, await customer(s, OP)); await customer(s, NEW, await customer(s, NP)); before = OP; after = NP; pdfBill = NP; pdfCust = NEW; }
      else if (k === 'S6-16') { NEW = nm('BT-S6-16 New'); oid = await customer(s, OLD); await customer(s, NEW); before = /This customer/i; after = /This customer/i; pdfBill = NEW; pdfCust = null; }
      else if (k === 'S6-6') { const PP = nm('BT-S6-6 Picked Payer'); NEW = nm('BT-S6-6 New'); oid = await customer(s, OLD); jobPayer = await customer(s, PP); await customer(s, NEW); before = PP; after = PP; pdfBill = PP; pdfCust = NEW; }
      else { const DP = nm('BT-S6-14 Default Payer'); NEW = nm('BT-S6-14 New With Default'); oid = await customer(s, OLD); await customer(s, NEW, await customer(s, DP)); before = /This customer/i; after = DP; pdfBill = DP; pdfCust = NEW; }
      const nid = (await call(s, '/api/customers?pagination%5BrowsPerPage%5D=5&search=' + encodeURIComponent(NEW))).j?.data?.collection?.find((x: any) => x.name === NEW)?.id; await asset(s, nid, `BT-${k} New Unit`);
      const W = await workOrder(s, oid, `BT-${k} Unit`); if (jobPayer) await billTo(s, W.id, jobPayer); await makeComplete(s, W.id); await invoiceWO(s, W.id); const num0 = (await view(s, W.id)).display_number;
      await openJob(page, W.id); await expect(body(page)).toContainText(OLD); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);           // step 1
      await expect(BT(page)).toContainText(before); expect(norm(await BT(page).innerText())).not.toContain('arrow_drop_down'); await stepShot(page, 2);               // step 2: locked
      await hoverCard(page, OLD); await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);                    //         no Change Customer while invoiced
      await reverseOnFinance(page); await stepShot(page, 3);                                                                                                           // steps 3–4 (k S6-7 numbering) — confirm, then Complete
      expect((await view(s, W.id)).status).toMatch(/complete/i); await expect(BT(page)).toContainText(before); expect(norm(await BT(page).innerText()), 'no longer locked').toContain('arrow_drop_down');
      const d = await startChange(page, OLD, NEW); await finish(page, d); await stepShot(page, 5);                                                                     // steps 5–6
      await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(after);
      await createInvoice(page, W.id); const w = await view(s, W.id); expect(w.status).toMatch(/invoiced/i); expect(w.display_number, 'same invoice number').toBe(num0); await stepShot(page, 7);   // step 7
      const pd = await printPdf(page); const t = norm(pd.text); await stepShot(page, 8);                                                                                // step 8
      expect(t).toMatch(new RegExp('BILL TO.*' + esc(pdfBill)));
      if (pdfCust) expect(t).toMatch(new RegExp('CUSTOMER.*' + esc(pdfCust))); else expect(pd.items.some((i: any) => i.page === 1 && /^customer$/i.test(i.str.trim())), 'no Customer block heading (it bills itself)').toBeFalsy();
    });
  }
});

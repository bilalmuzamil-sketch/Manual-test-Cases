// 17 · AccountingHub — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA sites (qb1 / sv12289, 10 Dec 2026, run62/s18.mjs) before it was
// automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 18 (accounting follows the Bill To) — quoted
// in the manual case. NOT automated here: 10005190 ("Staging - …", credits; not available on the QA branch).
// SITE PRECONDITION: AccountingHub is LIVE for the organization (qb1/sv12289 went live 10 Dec 2026, L0807) and the signed-in user has
// Accounting access (the Admin role has every permission). AccountingHub lives in the same app under /accounting.
// TRAPS encoded below:
//  - AccountingHub's invoice reference follows the site's invoice prefix (10 Dec on qb1: "S-NNNNN"; 15 Dec on sv12289 the invoices are
//    INV-S12289-NNNNN) — so rows are filtered and matched on the trailing digits only, never on a prefix (L0866).
//  - The Invoices list remembers its Customer filter between visits — ahInvoice clears it first (clearAhCustomer, L0810).
//  - A new invoice/payment can take MINUTES to arrive (sync) — every AccountingHub read polls (up to ~8 min), so these tests run long.
//  - Create Invoice opens "New Customer Payment": never close it (closing cancels the invoice, L0789) — settleAfterCreateInvoice reloads.
//  - Reverse is BLOCKED on a PAID invoice once AccountingHub is live — the reverse case uses an unpaid invoice (as its preconditions say).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, workOrder, billTo, fixedLine, completeLines, invoiceExact, deposit, view, EXEMPT, nm } from '../fixtures/api.js';
import { clickCreateInvoice, dlg, norm, woBillTo, settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const tail = (n: string) => n.replace(/^.*-/, '');
async function exempt(s: any, name: string) { const id = await customer(s, name, null, { shop_supplies_charge: 0 }); await setCustomer(s, id, name, { shop_supplies_charge: 0 }, EXEMPT); return id; }
async function completeFor(s: any, cid: string, payer: string | null, amt: string) { const w = await workOrder(s, cid, 'BT-S18 Unit'); if (payer) await billTo(s, w.id, payer); await fixedLine(s, w.id, amt); await completeLines(s, w.id); return w; }
async function createInvoice(page: Page, id: string) {
  await openFinance(page, id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await expect(ci).toBeVisible();
  await clickCreateInvoice(page, ci); await settleAfterCreateInvoice(page); await openFinance(page, id);
}
async function poll<T>(fn: () => Promise<T>, ok: (v: T) => boolean, tries = 16, wait = 30_000): Promise<T> { let v = await fn(); for (let i = 1; i < tries && !ok(v); i++) { await new Promise((r) => setTimeout(r, wait)); v = await fn(); } return v; }
/** The Invoices list REMEMBERS its Customer filter between visits (per user, server-side: a plain /accounting/sales/invoices opens as ?customer_id=…;
 *  16 Dec 2026 on Staging another test's batch print left "Customer: …" set, so the S-<tail> search matched nothing, L0810). Clear it first. */
async function clearAhCustomer(page: Page) {
  const chip = page.locator('main button').filter({ hasText: /^\s*Customer:/ }).first(); if (!(await chip.count())) return;
  await chip.click(); await page.waitForTimeout(1500); const c = page.locator('[data-test-id=filter_clear_selection_customer_id]');
  if (await c.count()) { await c.first().click(); await page.waitForTimeout(2500); } await page.keyboard.press('Escape'); await page.waitForTimeout(1500);
  expect(await page.locator('main button').filter({ hasText: /^\s*Customer:/ }).count(), 'the remembered Customer filter is cleared').toBe(0);
}
/** AccountingHub → Sales → Invoices: the row(s) for S-<tail>, opened → customer and total. */
async function ahInvoice(page: Page, number: string) {
  const want = tail(number);
  const n = await poll(async () => { await page.goto(`${APP}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000); await clearAhCustomer(page); const f = page.locator('main input:visible').first(); if (await f.count()) { await f.fill(want); await page.waitForTimeout(4000); } return page.locator('main tbody tr').filter({ hasText: want }).count(); }, (c) => c > 0, 24);   // ~15 min: Staging took >10 min once (S-44222)
  expect(n, `${want} arrived in AccountingHub`).toBeGreaterThan(0);
  await page.locator('main tbody tr').filter({ hasText: want }).first().click(); await page.waitForTimeout(7000); const t = norm(await page.locator('main').innerText());
  return { customer: (t.match(/Customer (.+?) Location/) || [])[1] || '', total: (t.match(/Total (\$[\d,.]+)/) || [])[1] || '', text: t };
}
/** AccountingHub → Sales → Customers → the account: open balance + Transaction History text ('' when there is no account). */
async function ahAccount(page: Page, name: string) {
  await page.goto(`${APP}/accounting/sales/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000); await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(5000);
  const r = page.locator('main tbody tr').filter({ hasText: name }); if (!(await r.count())) return { found: false, open: '', history: '' };
  await r.first().click(); await page.waitForTimeout(7000); const t = norm(await page.locator('main').innerText());
  return { found: true, open: (t.match(/Open balance (\$[\d,.]+)/) || [])[1] || '', history: (t.split(/DATE TYPE REFERENCE AMOUNT BALANCE STATUS/i)[1] || t).trim() };
}
const has = (h: string, ...want: string[]) => want.every((w) => h.includes(w));
async function reverseOnFinance(q: Page) {
  await q.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await q.waitForTimeout(4000);
  const kb = q.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
  for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await q.waitForTimeout(1200); const it = q.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await q.keyboard.press('Escape'); }
  expect(found, 'the invoice menu offers Reverse').toBeTruthy(); const d = dlg(q); await expect(d).toBeVisible();
  await d.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await q.waitForTimeout(5000); await q.reload({ waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000);
}

test.describe('17 · AccountingHub', () => {
  test.describe.configure({ timeout: 25 * 60_000 });

  test('10000852 · A self-billed invoice reaches AccountingHub on its own customer @c10000852', async ({ s, page }) => {
    const So = nm('BT-S18-4 Solo'); const so = await exempt(s, So); const W = await completeFor(s, so, null, '90.00');
    await openFinance(page, W.id); await expect(page.locator('button:visible', { hasText: 'Create Invoice' }).first()).toBeVisible(); await stepShot(page, 1);     // step 1
    await createInvoice(page, W.id); const v = await view(s, W.id); expect(v.status).toMatch(/invoiced/i); expect(Number(v.invoice_total ?? v.invoice_balance)).toBe(90); await stepShot(page, 2);   // step 2
    const a = await ahInvoice(page, v.display_number || W.number); expect(a.customer).toContain(So); expect(a.total).toBe('$90.00'); await stepShot(page, 3);        // step 3
  });

  test('10000848 · A bill-to invoice reaches AccountingHub and its AR aging under the payer @c10000848', async ({ s, page }) => {
    const F = nm('BT-S18-1 Fleet'), P = nm('BT-S18-1 Payer'); const f = await exempt(s, F); const p = await exempt(s, P); const W = await completeFor(s, f, p, '210.00');
    await openFinance(page, W.id); await expect(page.locator('button:visible', { hasText: 'Create Invoice' }).first()).toBeVisible(); await stepShot(page, 1);     // step 1
    await createInvoice(page, W.id); const v = await view(s, W.id); expect(Number(v.invoice_balance)).toBe(210); await stepShot(page, 2);                            // step 2
    const a = await ahInvoice(page, v.display_number || W.number); expect(a.customer).toContain(P); expect(a.total).toBe('$210.00'); await stepShot(page, 3);          // step 3
    const d = new Date().toISOString().slice(0, 10);
    const rows = await poll(async () => { await page.goto(`${APP}/accounting/reports/ar-aging-summary?as_of=${d}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(9000); await stepShot(page, 4);   // step 4
      return { p: (await page.locator('main tr').filter({ hasText: P }).allInnerTexts()).map(norm), f: (await page.locator('main tr').filter({ hasText: F }).allInnerTexts()).map(norm) }; }, (r) => r.p.length > 0, 8);
    await expect(page.locator('main')).toContainText(/aging/i);
    expect(rows.p.length, 'the payer has a row').toBeGreaterThan(0); expect(rows.p[0].match(/\$210\.00/g)?.length, 'current bucket and balance $210.00').toBeGreaterThanOrEqual(2); await stepShot(page, 5);   // step 5
    for (const r of rows.f) expect(r, 'the Fleet row carries nothing for this invoice').not.toContain('$210.00'); await stepShot(page, 6);                            // step 6
  });

  test('10000850 · Reverse keeps the AccountingHub reversal and the new invoice arrives as new @c10000850', async ({ s, page }) => {
    const F = nm('BT-S18-2 Fleet'), P = nm('BT-S18-2 Payer'), NP = nm('BT-S18-2 New Payer'); const f = await exempt(s, F); const p = await exempt(s, P); await exempt(s, NP);
    const W = await completeFor(s, f, p, '210.00'); await invoiceExact(s, W.id, '210.00'); const number = (await view(s, W.id)).display_number || W.number;
    await ahInvoice(page, number);                                                                                                             // precondition: already in AccountingHub
    await openFinance(page, W.id); await expect(page.locator('main')).toContainText(/INV-/); await stepShot(page, 1);                                                  // step 1
    await reverseOnFinance(page); expect((await view(s, W.id)).status).toMatch(/complete/i); await stepShot(page, 2);                                                  // step 2
    await page.locator('.q-tab', { hasText: /Lines|Customer/ }).first().click().catch(() => {}); await expect(woBillTo(page)).toContainText(P); expect(norm(await woBillTo(page).innerText())).toContain('arrow_drop_down'); await stepShot(page, 3);   // step 3: not locked
    await woBillTo(page).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-menu:visible')).toBeVisible(); await stepShot(page, 4);              // step 4
    await woBillTo(page).locator('input').fill(NP); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: NP }).first().click(); await page.waitForTimeout(2500);
    await expect(woBillTo(page)).toContainText(NP); await stepShot(page, 5);                                                                                             // step 5
    await openFinance(page, W.id); await expect(page.locator('button:visible', { hasText: 'Create Invoice' }).first()).toBeVisible(); await stepShot(page, 6);         // step 6
    await createInvoice(page, W.id); expect((await view(s, W.id)).display_number || W.number, 'same invoice number').toBe(number); await stepShot(page, 7);            // step 7
    const want = tail(number); await stepShot(page, 8);                                                                                                                 // step 8
    const old = await poll(() => ahAccount(page, P), (a) => has(a.history, want), 12); expect(old.history, 'the first invoice stays under the payer (its reversal record)').toContain(want);
    const nw = await poll(() => ahAccount(page, NP), (a) => has(a.history, want), 12); expect(nw.found).toBeTruthy(); expect(nw.history, 'the new invoice is a new entry under the new payer').toContain(want);
  });

  test('10000851 · A deposit, invoice and payment reach AccountingHub under the payer\'s account @c10000851', async ({ s, page }) => {
    const F = nm('BT-S18-3 Fleet'), P = nm('BT-S18-3 Payer'); const f = await exempt(s, F); const p = await exempt(s, P);
    const W = await workOrder(s, f, 'BT-S18-3 Unit'); await billTo(s, W.id, p); await fixedLine(s, W.id, '210.00'); await deposit(s, W.id, 50); await completeLines(s, W.id);
    await openFinance(page, W.id); await expect(page.locator('main')).toContainText('$50.00'); await stepShot(page, 1);                                                 // step 1
    await createInvoice(page, W.id); let v = await view(s, W.id); expect(Number(v.invoice_balance), 'Balance $160.00 ($210.00 − $50.00)').toBe(160); await stepShot(page, 2);   // step 2
    await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); const d = dlg(page); await stepShot(page, 3);   // step 3
    await d.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click());
    const amt = d.locator('label').filter({ hasText: /Payment amount/i }).locator('input').first(); if (await amt.count()) { await amt.fill('160.00'); await amt.press('Tab'); }
    await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await page.waitForTimeout(5000);
    v = await view(s, W.id); expect(Number(v.invoice_balance), 'paid: $50.00 deposit + $160.00 payment').toBe(0);
    const acc = await poll(() => ahAccount(page, P), (a) => has(a.history, '50.00', '210.00', '160.00'), 16); await stepShot(page, 4);                                   // step 4
    expect(acc.found).toBeTruthy(); expect(acc.history).toContain('$50.00'); expect(acc.history).toContain('$210.00'); expect(acc.history).toContain('$160.00');
    const fl = await ahAccount(page, F); if (fl.found) for (const x of [tail(v.display_number || W.number), '$160.00']) expect(fl.history, 'the Fleet account shows none of the three').not.toContain(x); await stepShot(page, 5);   // step 5
  });
});

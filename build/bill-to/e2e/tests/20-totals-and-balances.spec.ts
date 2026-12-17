// 20 · Totals and balances follow the Bill To — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10 Dec 2026, run62/s20a.mjs, seed20.mjs) before it
// was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538) — quoted in the manual case.
// Exact amounts: tax-Exempt customers, no shop supplies, one Fixed Line Total line (invoicedFor). Reports: A/R Aging Summary searched by name;
// Sales By Customer / Sales by Rep filtered with the report's own Customer filter (the table draws only the rows on screen — rp.mjs).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, asset, workOrderAt, billTo, fixedLine, completeLines, invoiceExact, payFull, deposit, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { openCustomer, dlg, woBillTo, norm, settleAfterCreateInvoice , hideAccountingHub } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

async function exempt(s: any, name: string, extra: Record<string, unknown> = {}) { const id = await customer(s, name, null, { shop_supplies_charge: 0, ...extra }); await setCustomer(s, id, name, { shop_supplies_charge: 0, ...extra }, EXEMPT); return id; }
async function invoicedFor(s: any, cid: string, payer: string | null, amt: string, a?: { contact_id: string; vehicle_id: string }) {
  const w = await workOrderAt(s, cid, a || await asset(s, cid, 'BT-TOT Unit ' + amt)); if (payer) await billTo(s, w.id, payer); await fixedLine(s, w.id, amt); await completeLines(s, w.id); await invoiceExact(s, w.id, amt); return { id: w.id, number: (await view(s, w.id)).display_number };
}
async function tab(page: Page, id: string, t: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await page.waitForTimeout(4000); }
const row = (page: Page, num: string) => page.locator('main tbody tr:visible').filter({ hasText: num }).first();
const tabRows = (page: Page) => page.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
async function statement(page: Page) { return norm((await printPdf(page, () => page.locator('[data-test-id=button_print_statement]').first().click())).text); }
async function aging(page: Page, names: string[]) {   // narrow with the report's own "Customer: All customers" chip (no search box; L0857)
  // 15 Dec 2026: the chip is a button; its menu takes TYPED text and ticks options (.filter-panel__option / label); the address then carries
  // ?customerIds= (same recipe as build/aging-reports/exec/filt.mjs). Each FULL customer name is typed and ticked — a shortened "BT-TOT-1 <stamp>"
  // matches no customer ("BT-TOT-1 Payer <stamp>"), which is why the earlier version never took. Fails loudly when the filter did not take.
  await page.goto(`${APP}/reports/ar-aging-summary`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
  await page.locator('main button', { hasText: /Customer:/ }).first().click(); await page.waitForTimeout(1500); const m = page.locator('.q-menu').last();
  let n = 0;
  for (const name of names) { const inp = m.locator('input').first(); await inp.fill(''); await inp.pressSequentially(name, { delay: 30 }); await page.waitForTimeout(3500);
    const o = m.locator('[role=checkbox], .filter-panel__option, label, .q-item').filter({ hasText: name }).first(); if (await o.count()) { await o.click(); n++; } await page.waitForTimeout(800); }   // q-checkbox DIVs on Staging (16 Dec)
  await page.keyboard.press('Escape'); await page.waitForTimeout(5000);
  expect(page.url(), `the Customer filter took (${n} of ${names.length} customers ticked)`).toContain('customerIds='); }
const agingRow = (page: Page, name: string) => page.locator('main tbody tr:visible').filter({ hasText: name }).first();
/** A report page filtered to the given customers with its own Customer filter. */
async function report(page: Page, path: string, names: string[]) {
  await page.goto(`${APP}${path}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
  // 15 Dec 2026: the "Customer:" chip is a button; its menu takes TYPED text and ticks .filter-panel__option / label options; the address then carries
  // ?customerIds= (recipe from build/aging-reports/exec/filt.mjs). Fails loudly when the filter did not take.
  // Sales By Representative (15 Dec 2026, v26.50.2) has no Customer chip — only "Date: This month" and "Show Unassigned": read it unfiltered.
  const chipBtn = page.locator('main button', { hasText: /Customer:/ });
  if (!(await chipBtn.count())) { const ex = page.getByRole('button', { name: /^Expand all/ }).first(); if (await ex.count()) { await ex.click(); await page.waitForTimeout(4000); }   // rows fold under each representative
    return norm(await page.locator('body').innerText()); }
  await chipBtn.first().click(); await page.waitForTimeout(1500); const m = page.locator('.q-menu').last();
  // 16 Dec 2026 (Staging v26.50.2): the options are q-checkbox DIVs (role=checkbox), and the chip offers ONLY customers with sales in the report's
  // period at the location (it searches /api/reporting/reports/sales-by-customer/customers?…&search=) — a customer with no invoice yet answers "No results".
  let ticked = 0; const none: string[] = [];
  for (const n of names) { const inp = m.locator('input').first(); await inp.fill(''); await inp.pressSequentially(n, { delay: 30 }); await page.waitForTimeout(5000);
    const o = m.locator('[role=checkbox], .filter-panel__option, .q-item').filter({ hasText: n }).first(); if (await o.count()) { await o.click(); ticked++; } else none.push(n); await page.waitForTimeout(800); }
  await page.keyboard.press('Escape'); await page.waitForTimeout(5000);
  if (!ticked) { console.log(`report(${path}): no sales yet for ${none.join(', ')} — not offered by the Customer chip; reading the report unfiltered`); return norm(await page.locator('body').innerText()); }
  expect(page.url(), `the Customer filter took (${ticked} ticked; not offered: ${none.join(', ') || 'none'})`).toContain('customerIds='); return norm(await page.locator('body').innerText());
}
const money = /\$[\d,]+\.\d{2}/g;

test.describe('20 · Totals and balances follow the Bill To', () => {

  test('10000873 · The payer balance matches on its Invoices tab, A/R Aging and statement @c10000873', async ({ s, page }) => {
    const B = nm('BT-TOT-1 Branch'), P = nm('BT-TOT-1 Payer'); const b = await exempt(s, B); const p = await exempt(s, P);
    const J1 = await invoicedFor(s, b, p, '210.00'), J2 = await invoicedFor(s, p, null, '95.50'), J3 = await invoicedFor(s, b, null, '40.00');
    await tab(page, p, 'Invoices'); await expect(row(page, J1.number)).toContainText('$210.00'); await expect(row(page, J1.number)).toContainText(B); await expect(row(page, J2.number)).toContainText('$95.50'); await stepShot(page, 1);   // step 1
    expect(Number((await view(s, J1.id)).invoice_balance) + Number((await view(s, J2.id)).invoice_balance)).toBe(305.5);
    let st = await statement(page); expect(st).toContain(J1.number); expect(st).toContain(J2.number); expect(st).toContain('305.50'); await stepShot(page, 4);            // step 4
    await tab(page, b, 'Invoices'); const r = await tabRows(page); expect(r.length).toBe(1); expect(r[0]).toContain(J3.number); expect(r[0]).toContain('$40.00'); await stepShot(page, 2);   // step 2
    st = await statement(page); expect(st).toContain(J3.number); expect(st).not.toContain(J1.number); expect(st).toContain('40.00'); await stepShot(page, 5);            // step 5
    await aging(page, [P, B]); await expect(agingRow(page, P)).toContainText('$305.50'); await expect(agingRow(page, B)).toContainText('$40.00'); await stepShot(page, 3);   // step 3
  });

  test('10000874 · A payer part payment lowers its balance on every screen, not the customer @c10000874', async ({ s, page }) => {
    const B = nm('BT-TOT-2 Branch'), P = nm('BT-TOT-2 Payer'); const b = await exempt(s, B); const p = await exempt(s, P);
    const J1 = await invoicedFor(s, b, p, '210.00'), J2 = await invoicedFor(s, p, null, '95.50'), J3 = await invoicedFor(s, b, null, '40.00');
    await tab(page, p, 'Invoices'); await expect(row(page, J1.number)).toContainText('$210.00'); await expect(row(page, J2.number)).toContainText('$95.50'); await stepShot(page, 1);   // step 1
    const r1 = row(page, J1.number); await r1.hover().catch(() => {}); await r1.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1200); await stepShot(page, 2);   // step 2
    await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); const d = dlg(page); await expect(d).toContainText(J1.number); await expect(d).toContainText('$210.00'); await stepShot(page, 3);   // step 3
    const amt = d.locator('tbody tr').filter({ hasText: J1.number }).first().locator('input').last(); await amt.fill('100.00'); await amt.press('Tab'); await expect(amt).toHaveValue(/100(\.00)?/);   // the invoice row's Payment box ("Payment amount" is a read-out)
    await expect(d).toContainText(/Payment amount:?\s*\$\s*100\.00/); await stepShot(page, 4);   // step 4
    await d.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await stepShot(page, 5);   // step 5
    await d.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await page.waitForTimeout(5000); await stepShot(page, 6);   // step 6
    expect(norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '))).not.toMatch(/error|failed/i);
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); expect(Number((await view(s, J1.id)).invoice_balance)).toBe(110); await expect(row(page, J1.number)).toContainText('$110.00'); await stepShot(page, 7);   // step 7
    await aging(page, [P, B]); await expect(agingRow(page, P)).toContainText('$205.50'); await expect(agingRow(page, B)).toContainText('$40.00'); await stepShot(page, 8);   // step 8
    await tab(page, p, 'Invoices'); expect(await statement(page)).toContain('205.50'); await stepShot(page, 9);                                                          // step 9
    await tab(page, b, 'Invoices'); const r = await tabRows(page); expect(r.length).toBe(1); expect(r[0]).toContain(J3.number); expect(r[0]).toContain('$40.00'); await stepShot(page, 10);   // step 10
    void J2;
  });

  test('10000875 · A deposit taken under the payer lowers what the payer owes on every screen @c10000875', async ({ s, page }) => {
    const B = nm('BT-TOT-3 Branch'), P = nm('BT-TOT-3 Payer'); const b = await exempt(s, B); const p = await exempt(s, P);
    const w = await workOrderAt(s, b, await asset(s, b, 'BT-TOT-3 Unit')); await billTo(s, w.id, p); await fixedLine(s, w.id, '210.00');
    await call(s, '/api/work-orders/change-status', { id: w.id, status: 'approved' }); await deposit(s, w.id, 50); await completeLines(s, w.id);
    await tab(page, p, 'Deposits'); await expect(row(page, w.number)).toContainText('$50.00'); await stepShot(page, 1);                                                  // step 1
    await openFinance(page, w.id); await expect(page.locator('button:visible', { hasText: 'Create Invoice' }).first()).toBeVisible(); await expect(page.locator('main')).toContainText('$50.00'); await stepShot(page, 2);   // step 2
    await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 3);   // step 3
    const v = await view(s, w.id); expect(v.status).toMatch(/invoiced/i); expect(Number(v.invoice_balance)).toBe(160);
    await tab(page, p, 'Invoices'); await expect(row(page, w.number)).toContainText('$210.00'); await expect(row(page, w.number)).toContainText('$160.00'); await expect(row(page, w.number)).toContainText(B); await stepShot(page, 4);   // step 4
    await aging(page, [P, B]); await expect(agingRow(page, P)).toContainText('$160.00'); await stepShot(page, 5);                                               // step 5
    const br = page.locator('main tbody tr:visible').filter({ hasText: B }); if (await br.count()) await expect(br.first()).not.toContainText('$160.00');
    await tab(page, p, 'Invoices'); expect(await statement(page)).toContain('160.00'); await stepShot(page, 6);                                                          // step 6
  });

  test('10000876 · Sales by Customer counts a payer-billed invoice as the work customer sale @c10000876', async ({ s, page }) => {
    const B = nm('BT-TOT-4 Branch'), P = nm('BT-TOT-4 Payer'); const b = await exempt(s, B); const p = await exempt(s, P);
    await invoicedFor(s, b, p, '210.00'); await invoicedFor(s, p, null, '95.50'); await invoicedFor(s, b, null, '40.00');
    await report(page, '/reports/sales-by-customer', [B, P]); await stepShot(page, 1);                                                                                    // step 1
    await expect(page.locator('tbody tr:visible, .q-tr:visible').filter({ hasText: B }).first()).toContainText('$250.00');
    await expect(page.locator('tbody tr:visible, .q-tr:visible').filter({ hasText: P }).first()).toContainText('$95.50');
  });

  test('10005183 · Sales by Rep credits a payer-billed invoice to the work customer @c10005183', async ({ s, page }) => {
    // 15 Dec 2026: the signed-in admin is not a "Sales Rep" (and /api/auth/me gives no user id) — use the first active staff member marked Sales Rep,
    // as tests/22 10005353 does (api SalesRepresentativeAssignmentPolicy); BT_REP_EMAIL picks one.
    const em = (process.env.BT_REP_EMAIL || '').toLowerCase(); const st = (await call(s, '/api/staff?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=1000&pagination%5BsortBy%5D=first_name&search=' + encodeURIComponent(em))).j?.data;   // 16 Dec 2026: the Staff screen's own call — `limit`/`page` are IGNORED (30 rows of 290 on Staging), pagination[rowsPerPage] is not
    const list: any[] = st?.collection || st || [];
    // 16 Dec 2026 (Staging): more than 200 staff — read every page before deciding none is a Sales Rep
    for (let pg = 2; pg <= 20 && !em && list.length >= (pg - 1) * 200; pg++) { const more = (await call(s, `/api/staff?limit=200&page=${pg}`)).j?.data; const m: any[] = more?.collection || more || []; if (!m.length) break; list.push(...m); }
    const isRep = (x: any) => !!(x.is_sales_rep ?? x.isSalesRep ?? x.sales_rep) && x.is_active !== false;
    const row = list.find((x: any) => (!em || String(x.email).toLowerCase() === em) && isRep(x)) || list.find(isRep);
    expect(row, 'site precondition: a staff member marked "Sales Rep" (Settings → Staff)').toBeTruthy();
    const rep = { sales_representatives: [{ side: 'primary', user_id: row.user_id || row.id }] };
    const B = nm('BT-TOT-6 Branch'), P = nm('BT-TOT-6 Payer'); const b = await exempt(s, B, rep); const p = await exempt(s, P, rep);
    const J1 = await invoicedFor(s, b, p, '210.00'), J2 = await invoicedFor(s, p, null, '95.50');
    const t = await report(page, '/reports/sales-by-representative', [B, P]); await stepShot(page, 1);                                                                   // step 1
    const near = (num: string) => { const i = t.indexOf(num); return i < 0 ? '' : t.slice(Math.max(0, i - 200), i + 200); };
    expect(near(J1.number), "J1's sale is labelled with the branch").toContain(B); expect(near(J1.number)).toContain('$210.00');
    expect(near(J2.number), "J2's sale is labelled with the payer").toContain(P);
  });

  test('10005184 · Reversing and invoicing a new payer moves the balance off the old payer @c10005184', async ({ s, page }) => {
    await hideAccountingHub(page);   // AccountingHub blocks Reverse on this site (L0844); the case is about balances
    const B = nm('BT-TOT-5 Branch'), P = nm('BT-TOT-5 Payer'), NP = nm('BT-TOT-5 New Payer'); const b = await exempt(s, B); const p = await exempt(s, P); const np = await exempt(s, NP);
    const J1 = await invoicedFor(s, b, p, '210.00'), J2 = await invoicedFor(s, p, null, '95.50');
    await aging(page, [P, B, NP]); await expect(agingRow(page, P)).toContainText('$305.50'); await stepShot(page, 1);                                                // step 1
    await openFinance(page, J1.id); await expect(page.locator('main')).toContainText('$210.00'); await stepShot(page, 2);                                               // step 2
    const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); for (let i = 0; i < await kb.count(); i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); break; } await page.keyboard.press('Escape'); }   // step 3
    await page.waitForTimeout(1500); const cf = page.locator('.q-dialog:visible'); if (await cf.count()) await cf.last().locator('button', { hasText: /^\s*(Reverse|Yes|Confirm)\s*$/i }).last().click(); await stepShot(page, 4);   // step 4
    await page.waitForTimeout(5000); expect((await view(s, J1.id)).status).toMatch(/complete/i); await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    await expect(woBillTo(page)).toContainText(P); await stepShot(page, 5);                                                                                             // step 5
    await woBillTo(page).click(); await page.waitForTimeout(1800); await woBillTo(page).locator('input').fill(NP); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: NP }).first().click(); await page.waitForTimeout(2500);
    await expect(woBillTo(page)).toContainText(NP); await stepShot(page, 6);                                                                                            // step 6
    await openFinance(page, J1.id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 7);   // step 7
    expect((await view(s, J1.id)).status).toMatch(/invoiced/i);
    await aging(page, [P, B, NP]); await expect(agingRow(page, P)).toContainText('$95.50'); await expect(agingRow(page, NP)).toContainText('$210.00'); await stepShot(page, 8);   // step 8
    await tab(page, p, 'Invoices'); const r = await tabRows(page); expect(r.length).toBe(1); expect(r[0]).toContain(J2.number); expect(r[0]).toContain('$95.50'); await stepShot(page, 9);   // step 9
    await tab(page, np, 'Invoices'); const st = await statement(page); expect(st).toContain(J1.number); expect(st).toContain('210.00'); await stepShot(page, 10);        // step 10
  });

  test('10005332 · The asset Invoices tab names the customer the work was for, not the payer @c10005332', async ({ s, page }) => {
    const B = nm('BT-TOT-7 Branch'), P = nm('BT-TOT-7 Payer'); const b = await exempt(s, B); const p = await exempt(s, P); const a = await asset(s, b, `BT-TOT-7 Unit ${nm('').trim()}`);
    const J1 = await invoicedFor(s, b, p, '100.00', a), J2 = await invoicedFor(s, b, null, '100.00', a);
    await openCustomer(page, b); await page.goto(`${APP}/customers/vehicle/${a.vehicle_id}/work-orders?companyId=${b}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await stepShot(page, 1);   // step 1
    await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 2);            // step 2
    await expect(row(page, J1.number)).toBeVisible(); await expect(row(page, J2.number)).toBeVisible(); await expect(page.locator('main')).not.toContainText(P);
  });
});

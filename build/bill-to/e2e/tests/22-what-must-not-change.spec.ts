// 22 · What must not change — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10 Dec 2026, run62/sregA.mjs, sregB.mjs, sregC.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538) "what must not change" list —
// quoted in the manual case. Not automated yet (see README): 10000887 (imported historical invoice —
// needs the Invoices Import file), 10005354 (Staging - release day). Amounts: Fort Worth parts tax 5%.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, asset, workOrderAt, billTo, authorizer, contact, approve, makeComplete, invoiceWO, fixedLine, completeLines, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, woBillTo, pick, norm, settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

/** One part line of exactly $100.00 (the fixed-line call with the price on parts), shop supplies off on the customer. */
async function partLine(s: any, id: string) {
  return call(s, '/api/work-orders/lines/create', { work_order_id: id, line_name: 'ZZAUTOTEST part 100', description: 'ZZAUTOTEST part 100', time_estimate: '0', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: false, is_warranty: false, tech_story: '', fixed_line_total: '100.00', fixed_line_labor_price: '0', fixed_line_parts_price: '100.00', assigned_techs: [], another: false });
}
async function plain(s: any, name: string, extra: Record<string, unknown> = {}) { const id = await customer(s, name, null, { shop_supplies_charge: 0, ...extra }); await setCustomer(s, id, name, { shop_supplies_charge: 0, ...extra }); return id; }
async function tab(page: Page, id: string, t: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await page.waitForTimeout(4000); }
async function pickBT(page: Page, name: string) { await woBillTo(page).click(); await page.waitForTimeout(1800); await woBillTo(page).locator('input').fill(name); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await page.waitForTimeout(2500); }
/** column headings without the sort icon's ligature word ("No. arrow_drop_up"); a positive control proves the row was read (Rule 104) */
async function heads(page: Page, mustHave: string) { const h = (await page.locator('main thead th:visible').allInnerTexts()).map((x) => norm(x.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, ''))); expect(h, `positive control: the heading row shows "${mustHave}"`).toContain(mustHave); return h; }
const ci = (page: Page) => page.locator('button:visible', { hasText: 'Create Invoice' }).first();
async function report(page: Page, path: string, names: string[]) {
  await page.goto(`${APP}${path}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
  // 15 Dec 2026: the "Customer:" chip is a button; its menu takes TYPED text and ticks .filter-panel__option / label options; the address then carries
  // ?customerIds= (recipe from build/aging-reports/exec/filt.mjs). Fails loudly when the filter did not take.
  // 16 Dec 2026 (v26.50.2): Sales By Representative has no Customer chip and folds each representative's invoices — expand all and read it unfiltered.
  const chipBtn = page.locator('main button', { hasText: /Customer:/ });
  if (!(await chipBtn.count())) { const ex = page.getByRole('button', { name: /^Expand all/ }).first(); if (await ex.count()) { await ex.click(); await page.waitForTimeout(4000); }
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

test.describe('22 · What must not change', () => {

  test('10000882 · The truck and its history stay with the customer when someone else pays @c10000882', async ({ s, page }) => {
    const B = nm('BT-REG-1 Branch'), P = nm('BT-REG-1 Payer'); const b = await plain(s, B); const p = await plain(s, P);
    const U = `BT-REG-1 Unit ${nm('').trim()}`, PU = `BT-REG-1 Payer Unit ${nm('').trim()}`; const a = await asset(s, b, U); await asset(s, p, PU);
    const W = await workOrderAt(s, b, a); await billTo(s, W.id, p); await makeComplete(s, W.id); await invoiceWO(s, W.id);
    await tab(page, b, 'Assets'); await expect(page.locator('main')).toContainText(U); await stepShot(page, 1);                                                           // step 1
    await tab(page, p, 'Assets'); await expect(page.locator('main')).toContainText(PU); await expect(page.locator('main')).not.toContainText(U); await stepShot(page, 2);  // step 2
    await page.goto(`${APP}/customers/vehicle/${a.vehicle_id}/work-orders?companyId=${b}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
    { const st = page.locator('main').getByRole('button', { name: /^Status/ }).first();   // 16 Dec 2026: clear a remembered "Status: Imported" filter (L0813/L0880)
      if (/status=[^&]*imported/i.test(page.url()) || /Imported/i.test((await st.innerText().catch(() => '')) || '')) { await st.click(); await page.waitForTimeout(1500); await page.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first().click(); await page.waitForTimeout(1500); await page.mouse.click(1000, 700); await page.waitForTimeout(3500); } }
    await stepShot(page, 3);   // step 3
    const r = page.locator('main tbody tr:visible').filter({ hasText: W.number }).first(); await expect(r).toContainText(B);
  });

  test('10000883 · Tax follows the customer: a tax-exempt Bill To is still charged tax @c10000883', async ({ s, page }) => {
    const B = nm('BT-REG-2 Branch'), P = nm('BT-REG-2 Payer'); const b = await plain(s, B); const p = await customer(s, P, null, { shop_supplies_charge: 0 }); await setCustomer(s, p, P, { shop_supplies_charge: 0 }, EXEMPT);
    const W = await workOrderAt(s, b, await asset(s, b, 'BT-REG-2 Unit')); await partLine(s, W.id); await completeLines(s, W.id);
    await openFinance(page, W.id); let t = norm(await page.locator('main').innerText()); expect(t).toContain('$5.00'); expect(t).toContain('$105.00'); await stepShot(page, 1);   // step 1
    await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {}); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 2);   // step 2
    await pickBT(page, P); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 3);                                                                        // steps 3–4
    await openFinance(page, W.id); t = norm(await page.locator('main').innerText()); expect(t).toContain('$5.00'); expect(t).toContain('$105.00'); await stepShot(page, 5);      // step 5
    await ci(page).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 6);                                               // step 6
    const v = await view(s, W.id); expect(v.status).toMatch(/invoiced/i); expect(Number(v.invoice_balance)).toBe(105);
  });

  test('10000884 · Estimate emails still go to the customer contacts when someone else pays @c10000884', async ({ s, page }) => {
    const B = nm('BT-REG-3 Branch'), P = nm('BT-REG-3 Payer'); const b = await plain(s, B); const p = await plain(s, P);
    await contact(s, b, 'BT-REG-3', 'Branch Contact', { email: 'zzbt-reg-3-branch@yopmail.com' }); await contact(s, p, 'BT-REG-3', 'Payer Contact', { email: 'zzbt-reg-3-payer@yopmail.com' });
    const W = await workOrderAt(s, b, await asset(s, b, 'BT-REG-3 Unit')); await partLine(s, W.id);
    const send = async () => { await page.locator('i:visible').filter({ hasText: /^email$/ }).first().click(); await page.waitForTimeout(4000); return dlg(page); };
    await openFinance(page, W.id); await expect(page.locator('main')).toContainText(/Estimate/); await stepShot(page, 1);                                                  // step 1
    let d = await send(); await expect(d).toContainText('BT-REG-3 Branch Contact'); await expect(d).not.toContainText('BT-REG-3 Payer Contact'); await stepShot(page, 2); // step 2
    await d.locator('i, button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 3);   // step 3
    await page.locator('.q-tab', { hasText: /Lines/ }).first().click().catch(() => {}); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 4);   // step 4
    await pickBT(page, P); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 5);                                                                        // steps 5–6
    await openFinance(page, W.id); d = await send(); await expect(d).toContainText('BT-REG-3 Branch Contact'); await expect(d).not.toContainText('BT-REG-3 Payer Contact'); await stepShot(page, 7);   // step 7
    await d.locator('i, button').filter({ hasText: /^close$/ }).first().click();
  });

  test('10000886 · The Work Orders list, Board View and Tech View show no Bill To @c10000886', async ({ s, page }) => {
    const B = nm('BT-REG-5 Branch'), P = nm('BT-REG-5 Payer'), So = nm('BT-REG-5 Solo'); const b = await plain(s, B); const p = await plain(s, P); const so = await plain(s, So);
    const A = await workOrderAt(s, b, await asset(s, b, 'BT-REG-5 Unit')); await billTo(s, A.id, p); await approve(s, A.id); const Bj = await workOrderAt(s, so, await asset(s, so, 'BT-REG-5 Solo Unit')); await approve(s, Bj.id);
    // 15 Dec 2026: the view switches are icon-only buttons with fixed test ids (display_option_list / _tech_view / _board_view), aria-label List / Tech View / Board View.
    const viewBtn = async (id: string) => { await page.locator(`[data-test-id=display_option_${id}]`).first().click(); await page.waitForTimeout(6000); };
    await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000); await viewBtn('list'); await stepShot(page, 1);   // step 1
    // TRAP: the list REMEMBERS a status filter chip from earlier visits ("Status: Invoiced" hides these Approved work orders) — clear it first.
    const chip = page.locator('main button:visible').filter({ hasText: /^\s*Status:/ }).first(); if (await chip.count()) { await chip.locator('i').filter({ hasText: /^cancel$/ }).first().click({ timeout: 3000 }).catch(async () => { await chip.locator('button').last().click({ timeout: 5000 }).catch(() => {}); }); await page.waitForTimeout(3000); }   // 15 Dec 2026: the clear control is a nested <button> now
    await expect(page.locator('main button:visible').filter({ hasText: /^\s*Status:/ }), 'the remembered Status filter is cleared').toHaveCount(0);
    await page.locator('main button:visible').filter({ hasText: /^\s*(search\s*)?Search\s*$/ }).first().click().catch(() => {}); await page.waitForTimeout(1200);   // the box opens from "Search"
    await page.locator('main input:visible').first().fill(nm('').trim())   /* 15 Dec 2026: the search matches the typed words as one phrase — "BT-REG-5 <stamp>" finds nothing, the run stamp alone finds this run's records */ ; await page.waitForTimeout(4000);
    await expect(page.locator('main tbody tr:visible').filter({ hasText: A.number }).first()).toContainText(B); await expect(page.locator('main tbody tr:visible').filter({ hasText: Bj.number }).first()).toContainText(So);
    expect(await heads(page, 'Customer')).not.toContain('Bill To'); await expect(page.locator('main')).not.toContainText(P);
    for (const re of ['board_view', 'tech_view']) {        // steps 2–3
      await viewBtn(re); const t = norm(await page.locator('main').innerText()); if (t.includes(A.number.replace(/^S\d+-/, '')) || t.includes(A.number)) { expect(t).toContain(B); } expect(t).not.toContain(P); expect(t).not.toMatch(/Bill To/);
    }
  });

  test('10000888 · New Work Order and New Part Sale add no Bill To field, a default still applies @c10000888', async ({ s, page }) => {
    const P = nm('BT-REG-7 Payer'), B = nm('BT-REG-7 Branch'), So = nm('BT-REG-7 Solo'); const p = await plain(s, P); const b = await customer(s, B, p); const so = await plain(s, So);
    const U = `BT-REG-7 Unit ${nm('').trim()}`, SU = `BT-REG-7 Solo Unit ${nm('').trim()}`; await asset(s, b, U); await asset(s, so, SU);
    const labels = async (d: ReturnType<typeof dlg>) => (await d.locator('label').allInnerTexts()).map((x) => norm(x).replace(/ arrow_drop_down$/, '').split(' ')[0]);
    await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000);
    await page.locator('[data-test-id=button_new_work_order]').first().click(); let d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 1);              // step 1
    await pick(page, d, 'Customer', So, So); await pick(page, d, 'Asset', null, SU); const f1 = await labels(d); await stepShot(page, 2);                                // steps 2–3
    await expect(d.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0);
    await d.locator('i, button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(1500); await stepShot(page, 4);                                 // step 4
    const cf = page.locator('.q-dialog:visible').filter({ hasText: /Are you sure/ }); if (await cf.count()) await cf.getByRole('button', { name: /close|yes|discard/i }).last().click();
    await page.locator('[data-test-id=button_new_work_order]').first().click(); d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 5);                    // step 5
    await pick(page, d, 'Customer', B, B); await pick(page, d, 'Asset', null, U); expect(await labels(d), 'the same fields as step 1').toEqual(f1); await stepShot(page, 6);   // steps 6–7
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 8);            // step 8 (closes the New Line pop-up the same way: reload)
    await expect(page.locator('body')).toContainText(B); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 9);                                          // step 9
    await openCustomer(page, b); await page.locator('.q-tab').filter({ hasText: /^\s*Part Sales/ }).first().click(); await page.waitForTimeout(2000);
    await page.getByRole('button', { name: /new part sale/i }).first().click(); d = dlg(page); await expect(d.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0); await stepShot(page, 10);   // step 10
    await expect(d).toContainText(B); await stepShot(page, 11);                                                                                                            // step 11
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 12);            // step 12
    await expect(page.locator('body')).toContainText(B); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 13);                                          // step 13
  });

  test('10000889 · A self-billed work order invoices with one Bill To block and the same totals @c10000889', async ({ s, page }) => {
    const So = nm('BT-REG-8 Solo'); const so = await plain(s, So); const W = await workOrderAt(s, so, await asset(s, so, 'BT-REG-8 Unit')); await partLine(s, W.id); await completeLines(s, W.id);
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText())).toContain('$105.00'); await stepShot(page, 1);                                     // step 1
    await ci(page).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); expect(Number((await view(s, W.id)).invoice_balance)).toBe(105); await stepShot(page, 2);   // step 2
    const { items } = await printPdf(page); await stepShot(page, 3);                                                                                                      // step 3
    expect(items.some((i) => /^customer$/i.test(i.str.trim())), 'no Customer block').toBeFalsy(); expect(items.some((i) => /^bill to$/i.test(i.str.trim()))).toBeTruthy();
    await tab(page, so, 'Invoices'); await expect(page.locator('main tbody tr:visible').filter({ hasText: W.number }).first()).toContainText('$105.00'); await stepShot(page, 4);   // step 4
    expect(await heads(page, 'Total')).not.toContain('Customer');
  });

  test('10005195 · Sales reports still name the customer the work was for when someone else pays @c10005195', async ({ s, page }) => {
    const B = nm('BT-REG-9 Branch'), P = nm('BT-REG-9 Payer'); const b = await plain(s, B); const p = await plain(s, P);
    const W = await workOrderAt(s, b, await asset(s, b, 'BT-REG-9 Unit')); await partLine(s, W.id); await completeLines(s, W.id); await billTo(s, W.id, p);
    let t = await report(page, '/reports/sales-by-customer', [B, P]); expect(t).not.toMatch(new RegExp(`${B}[^$]*\\$100\\.00`)); await stepShot(page, 1);                   // step 1
    await openFinance(page, W.id); await expect(ci(page)).toBeVisible(); await stepShot(page, 2);                                                                         // step 2
    await ci(page).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); expect((await view(s, W.id)).status).toMatch(/invoiced/i); await stepShot(page, 3);   // step 3
    t = await report(page, '/reports/sales-by-customer', [B, P]); await stepShot(page, 4);                                                                                // step 4
    await expect(page.locator('tbody tr:visible, .q-tr:visible').filter({ hasText: B }).first()).toContainText('$100.00');
    const pr = page.locator('tbody tr:visible, .q-tr:visible').filter({ hasText: P }); if (await pr.count()) await expect(pr.first()).not.toContainText('$100.00');
  });

  test('10005352 · The Customers list, asset Invoices tab and a contact page load with Bill To data @c10005352', async ({ s, page }) => {
    const P = nm('BT-REG-11 Payer'), B = nm('BT-REG-11 Branch'); const p = await plain(s, P); const b = await customer(s, B, p); const a = await asset(s, b, `BT-REG-11 Unit ${nm('').trim()}`);
    const ct = await authorizer(s, b, 'BT-REG-11', 'Branch Contact'); const W = await workOrderAt(s, b, a); await call(s, '/api/work-orders/change-authorizer', { work_order_id: W.id, contact_id: ct }).catch(() => null);
    await makeComplete(s, W.id); await invoiceWO(s, W.id);
    const errs = async () => norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '));
    // 18 Dec 2026 (hand-over proof headed2-22): one request got no answer (net::ERR_FAILED on organization/feature-flags) and the app showed
    // "Network Error" although the page itself loaded. A lost request is not a broken page: on "Network Error" the step is done once more,
    // and only an error message that shows again (or any other error) fails the test.
    const noErrors = async (redo: () => Promise<void>) => {
      if (/network error/i.test(await errs())) { console.log('"Network Error" showed — one request got no answer; doing this step once more'); await redo(); }
      expect(await errs()).not.toMatch(/error|failed/i);
    };
    await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000); await noErrors(async () => { await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000); }); await stepShot(page, 1);   // step 1
    await page.locator('main button:visible').filter({ hasText: /^\s*(search\s*)?Search\s*$/ }).first().click(); await page.waitForTimeout(1200); await page.locator('main input:visible').first().fill(nm('').trim())   /* 15 Dec 2026: the search matches the typed words as one phrase — "BT-REG-11 <stamp>" finds nothing, the run stamp alone finds this run's records */ ; await page.waitForTimeout(4000);   // the box opens from "Search"                                     // step 2
    await expect(page.locator('main')).toContainText(B); await expect(page.locator('main')).toContainText(P); expect(await errs()).not.toMatch(/error|failed/i);
    await page.goto(`${APP}/customers/vehicle/${a.vehicle_id}/work-orders?companyId=${b}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await stepShot(page, 3);   // step 3
    await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(4000);
    await expect(page.locator('main tbody tr:visible').filter({ hasText: W.number }).first()).toBeVisible();
    await noErrors(async () => { await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(4000);
      await expect(page.locator('main tbody tr:visible').filter({ hasText: W.number }).first()).toBeVisible(); });
    await openCustomer(page, b); await page.locator('.q-tab').filter({ hasText: /^\s*Contacts/ }).first().click().catch(() => {}); await page.waitForTimeout(3000); await stepShot(page, 4);   // step 4
    await page.locator('main tbody tr:visible').filter({ hasText: /BT-REG-11\s*Branch\s*Contact/ }).first().click(); await page.waitForTimeout(4000);   // first and last name are separate cells
    await expect(page.locator('main')).toContainText('BT-REG-11');
    await noErrors(async () => { await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000); await expect(page.locator('main')).toContainText('BT-REG-11'); });
  });

  test('10005353 · Sales by Representative names the customer the work was for when another pays @c10005353', async ({ s, page }) => {
    // Only a staff member marked "Sales Rep" may be a customer's sales representative (api SalesRepresentativeAssignmentPolicy: "The selected staff member
    // is not a sales representative."; staff.is_sales_rep). BT_REP_EMAIL picks one; otherwise the first active staff member marked Sales Rep.
    const em = (process.env.BT_REP_EMAIL || '').toLowerCase(); const st = (await call(s, '/api/staff?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=1000&pagination%5BsortBy%5D=first_name&search=' + encodeURIComponent(em))).j?.data;   // 16 Dec 2026: the Staff screen's own call — `limit`/`page` are IGNORED (30 rows of 290 on Staging), pagination[rowsPerPage] is not
    const list: any[] = st?.collection || st || [];
    // 16 Dec 2026 (Staging): more than 200 staff — read every page before deciding none is a Sales Rep
    for (let pg = 2; pg <= 20 && list.length >= (pg - 1) * 200; pg++) { const more = (await call(s, `/api/staff?limit=200&page=${pg}`)).j?.data; const m: any[] = more?.collection || more || []; if (!m.length) break; list.push(...m); }
    const isRep = (x: any) => !!(x.is_sales_rep ?? x.isSalesRep ?? x.sales_rep) && x.is_active !== false;
    const row = list.find((x: any) => (!em || String(x.email).toLowerCase() === em) && isRep(x)) || list.find(isRep);
    expect(row, 'site precondition: a staff member marked "Sales Rep" (Settings → Staff)').toBeTruthy(); const rep = { sales_representatives: [{ side: 'primary', user_id: row.user_id || row.id }] };
    const B = nm('BT-REG-12 Branch'), P = nm('BT-REG-12 Payer'); const b = await plain(s, B, rep); const p = await plain(s, P);
    const W = await workOrderAt(s, b, await asset(s, b, 'BT-REG-12 Unit')); await partLine(s, W.id); await completeLines(s, W.id); await billTo(s, W.id, p);
    await openFinance(page, W.id); await expect(ci(page)).toBeVisible(); await stepShot(page, 1);                                                                         // step 1
    await ci(page).click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); expect((await view(s, W.id)).status).toMatch(/invoiced/i); await stepShot(page, 2);   // step 2
    const t = await report(page, '/reports/sales-by-representative', [B]); const i = t.indexOf(W.number); expect(i, 'the invoice is in the report').toBeGreaterThan(-1); await stepShot(page, 3);   // step 3
    const near = t.slice(Math.max(0, i - 200), i + 200); expect(near).toContain(B); expect(near).not.toContain(P);
  });
  // A credit with no invoice ("goodwill"): the customer's Invoices tab → "Issue Credit" → $ Amount, Outcome "Issue Store Credit", Reason → "Issue Credit".
  // The available credit shows as the tab's "Balance:" (a $15.00 credit = Balance -$15.00) and a Credit row (probed 15 Dec 2026).
  test('10000885 · A credit with no invoice stays on the one customer it is added to @c10000885', async ({ s, page }) => {
    const B = nm('BT-REG-4 Branch'), P = nm('BT-REG-4 Payer'); const b = await plain(s, B); const p = await plain(s, P); const W = await workOrderAt(s, b, await asset(s, b, 'BT-REG-4 Unit')); await billTo(s, W.id, p);
    const balance = async () => (norm(await page.locator('main').innerText()).match(/Balance:\s*(-?\$[\d,.]+)/) || [])[1];
    const credits = async () => (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((t) => /Credit/i.test(t) && t.includes('15.00'));
    await tab(page, b, 'Invoices'); expect(await balance(), 'available credit $0.00').toBe('$0.00'); await stepShot(page, 1);                                          // step 1
    await page.locator('button:visible').filter({ hasText: /Issue Credit/i }).first().click(); await page.waitForTimeout(2500); const d = dlg(page); await stepShot(page, 2);   // step 2
    await d.locator('label').filter({ hasText: /Amount/ }).locator('input').first().fill('15.00'); await d.getByText(/Issue Store Credit/).first().click().catch(() => {}); await page.waitForTimeout(600);
    await d.locator('label').filter({ hasText: /Reason/ }).locator('input, textarea').first().fill('ZZAUTOTEST goodwill credit'); await d.locator('button:enabled').filter({ hasText: /^\s*Issue Credit\s*$/i }).last().click(); await page.waitForTimeout(5000);
    await expect(page.locator('.q-notification').filter({ hasText: /Credit issued/ }).first()).toBeAttached();
    await tab(page, b, 'Invoices'); expect(await balance(), 'available credit $15.00').toBe('-$15.00'); expect((await credits()).length).toBeGreaterThan(0);
    await tab(page, p, 'Invoices'); expect(await balance(), "the payer's available credit is still $0.00").toBe('$0.00'); expect(await credits()).toHaveLength(0); await stepShot(page, 3);   // step 3
  });
});

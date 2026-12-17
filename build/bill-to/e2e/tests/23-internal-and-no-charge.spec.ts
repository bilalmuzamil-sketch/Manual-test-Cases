// 23 · Internal and No Charge work orders — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–10 Dec 2026, run62/s15.mjs) before it was
// automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 15 (Internal and No Charge) — quoted in
// the manual case.
// SITE PRECONDITION (checked in beforeAll, never switched by the test): Settings → Work Orders → "Internal Work Orders" ON, with an active
// Internal category and an active No Charge category (run62/p53_internal.mjs, p55_mkcat.mjs made "ZZ BT Internal" and "ZZ BT No Charge").
// TRAPS encoded below:
//  - An internal customer = customers/change with internal:true and default_internal_category_key:null (the Edit Customer box's own body).
//  - "Convert to No Charge" / "Convert to Billable" sit in ONE of the page's ⋮ menus — try each until the item is there; the window asks for a
//    category and its confirm button carries the same words as the menu item.
//  - The Change Customer button is invisible until the card is hovered; the picker lists only customers that have a contact.
//  - The Edit Customer window has no Cancel button — it is closed with its X (and an "Are you sure" confirm when something was typed).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, contact, asset, workOrderAt, partSale, billTo, approve, makeComplete, invoiceWO, call, nm , view } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, woBillTo, paysFor, menuItems, norm } from '../fixtures/ui.js';
import type { Page } from 'playwright/test';

const BT = woBillTo;
const card = (q: Page) => q.locator('.q-card').filter({ hasText: /Authorizer/ }).first();
const toasts = async (q: Page) => norm((await q.locator('.q-notification:visible').allInnerTexts().catch(() => [])).join(' | '));
let INTERNAL_KEY: string | null = null;
async function cust(s: any, name: string, o: { internal?: boolean; payer?: string; unit?: string; withContact?: boolean } = {}) {
  const id = await customer(s, name, o.payer || null, { shop_supplies_charge: 0 });
  // 15 Dec 2026: an internal customer with NO default internal category gets ordinary (billable) work orders (internal_category null) — give it the
  // site's first active internal category, as the Edit Customer window does when "Internal customer" is ticked
  await setCustomer(s, id, name, { shop_supplies_charge: 0, ...(o.payer ? { default_bill_to_company_id: o.payer } : {}), ...(o.internal ? { internal: true, default_internal_category_key: INTERNAL_KEY } : {}) });
  const a = o.unit ? await asset(s, id, o.unit) : null; if (o.withContact && !a) await contact(s, id, 'ZZ', 'BillTo');
  return { id, a };
}
async function expand(q: Page) { const ex = card(q).locator('i').filter({ hasText: /^(expand_more|keyboard_arrow_down)$/ }).first(); if (await ex.count() && await ex.isVisible().catch(() => false)) { await ex.click().catch(() => {}); await q.waitForTimeout(1200); } }
async function hasBillTo(q: Page) { return (await BT(q).count()) > 0 && (await BT(q).isVisible().catch(() => false)); }
/** ⋮ menu → want → category → confirm; then reload the job. */
async function convert(q: Page, id: string, want: 'Convert to No Charge' | 'Convert to Billable') {
  const dots = q.locator('main i:visible').filter({ hasText: /^more_vert$/ }); const n = await dots.count(); let found = false;
  for (let i = 0; i < n && !found; i++) { await dots.nth(i).click().catch(() => {}); await q.waitForTimeout(1300); if ((await menuItems(q)).some((t) => t.includes(want))) found = true; else { await q.keyboard.press('Escape'); await q.waitForTimeout(500); } }
  expect(found, `"${want}" is in a work order menu`).toBeTruthy();
  await q.locator('.q-menu:visible .q-item').filter({ hasText: want }).first().click(); await q.waitForTimeout(2000); const d = dlg(q);
  const sel = d.locator('label').filter({ hasText: /category/i }).first(); if (await sel.count()) { await sel.click(); await q.waitForTimeout(1500); const o = q.locator('.q-menu:visible .q-item').filter({ hasText: /ZZ BT/ }).first(); if (await o.count()) await o.click(); else await q.locator('.q-menu:visible .q-item').first().click().catch(() => {}); await q.waitForTimeout(1000); }
  await d.locator('button').filter({ hasText: new RegExp('^\\s*' + want + '\\s*$') }).last().click(); await q.waitForTimeout(4500); await openJob(q, id);
}
async function pickBillTo(q: Page, name: string) {
  await BT(q).click(); await q.waitForTimeout(1500); await BT(q).locator('input').fill(name); await q.waitForTimeout(2500); await q.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await q.waitForTimeout(2000);
  for (let i = 0; i < 2; i++) { const cfm = q.locator('.q-dialog:visible'); if (await cfm.count()) { await cfm.last().locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Change|Save)\s*$/i }).last().click().catch(() => {}); await q.waitForTimeout(2500); } }
}
const intBox = (q: Page) => dlg(q).locator('.q-checkbox, .q-toggle').filter({ hasText: /Internal customer/ }).first();
const ticked = (q: Page) => intBox(q).evaluate((e) => (e.getAttribute('aria-checked') || e.querySelector('[aria-checked]')?.getAttribute('aria-checked') || (e.classList.contains('q-checkbox--truthy') || e.querySelector('.q-checkbox__inner--truthy, .q-toggle__inner--truthy') ? 'true' : 'false')) === 'true');
async function openEdit(q: Page) { await q.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await q.waitForTimeout(1500); for (let i = 0; i < 20; i++) { if (!(await dlg(q).locator('.q-spinner, .q-btn--loading').count().catch(() => 0))) break; await q.waitForTimeout(500); } await q.waitForTimeout(800); await intBox(q).scrollIntoViewIfNeeded().catch(() => {}); }
async function closeX(q: Page) { await dlg(q).locator('i, button').filter({ hasText: /^close$/ }).first().click(); await q.waitForTimeout(1300); const cf = q.locator('.q-dialog:visible').filter({ hasText: 'Are you sure you want to close this dialog?' }); if (await cf.count()) { await cf.getByRole('button', { name: /^close$/i }).click(); await q.waitForTimeout(1300); } }
const refusal = (payer: string) => `${payer} is the Bill To for other customers or for open work orders or part sales. Remove it as their Bill To before making it internal.`;

test.describe('23 · Internal and No Charge work orders', () => {
  test.beforeAll(async ({ s }) => {
    const set = (await call(s, '/api/organizations/settings')).j?.data; expect(set?.internalWorkOrders, 'site precondition: Internal Work Orders is ON (Settings → Work Orders)').toBeTruthy();
    for (const list of ['internal', 'no_charge']) { const d = (await call(s, `/api/internal-work-orders/categories?list=${list}&archived=0`)).j?.data;   // data is a list or { collection } (15 Dec 2026)
      const arr = Array.isArray(d) ? d : (d?.collection || d?.categories || d?.items || []); expect(arr.length, `site precondition: an active ${list} category (got ${JSON.stringify(d).slice(0, 120)})`).toBeGreaterThan(0);
      if (list === 'internal') INTERNAL_KEY = arr[0].key ?? arr[0].category_key ?? arr[0].value ?? arr[0].id ?? null; }
    console.log('internal category key used for internal customers:', INTERNAL_KEY);
  });

  test('10000826 · An internal work order shows no Bill To field, while a billable work order does @c10000826', async ({ s, page }) => {
    const I = nm('BT-S15-1 Internal Shop'), F = nm('BT-S15-1 Fleet'); const i = await cust(s, I, { internal: true, unit: 'BT-S15-1 Shop Truck' }); const f = await cust(s, F, { unit: 'BT-S15-1 Unit' });
    const W1 = await workOrderAt(s, i.id, i.a!), W2 = await workOrderAt(s, f.id, f.a!);
    expect((await view(s, W1.id)).internal_category, 'precondition: the internal customer\'s work order is internal (read back)').toBeTruthy();
    await openJob(page, W2.id); await expect(page.locator('body')).toContainText(F); await stepShot(page, 1);                                                          // step 1
    await expand(page); await expect(card(page)).toContainText('Authorizer'); await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);          // step 2
    await openJob(page, W1.id); await expect(page.locator('body')).toContainText(I); await stepShot(page, 3);                                                          // step 3
    await expand(page); await expect(card(page)).toContainText('Authorizer'); expect(await hasBillTo(page), 'no Bill To field on the internal work order').toBeFalsy(); await stepShot(page, 4);   // step 4
  });

  for (const [cid, title, branchName, picked, defaultPayer] of [
    ['10000827', 'No Charge hides the Bill To, and converting back drops the picked payer', 'BT-S15-2 Fleet', 'BT-S15-2 Payer', null],
    ['10000828', 'Converting a No Charge work order back to billable starts from the default', 'BT-S15-3 Branch', 'BT-S15-3 Other Payer', 'BT-S15-3 Parent'],
  ] as const) test(`${cid} · ${title} @c${cid}`, async ({ s, page }) => {
    const Pk = nm(picked), D = defaultPayer ? nm(defaultPayer) : null, Bn = nm(branchName);
    const pk = await cust(s, Pk); const dp = D ? await cust(s, D) : null; const b = await cust(s, Bn, { unit: `${branchName.replace(/ (Fleet|Branch)$/, '')} Unit`, payer: dp?.id });
    const W = await workOrderAt(s, b.id, b.a!); await billTo(s, W.id, pk.id); await approve(s, W.id);
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(Bn); await stepShot(page, 1);                                                          // step 1
    await expand(page); await expect(BT(page)).toContainText(Pk); await stepShot(page, 2);                                                                              // step 2
    await convert(page, W.id, 'Convert to No Charge'); await expect(page.locator('body')).toContainText(/No Charge/i);   /* the status pill sits in the left card, outside <main>, on v26.50.2 */                        // step 3
    if (!D) { await expand(page); await expect(card(page)).toContainText('Authorizer'); expect(await hasBillTo(page), 'no Bill To on No Charge').toBeFalsy(); }   // step 4 (10000827)
    await convert(page, W.id, 'Convert to Billable'); await expect(page.locator('main')).not.toContainText(/^\s*No Charge\s*$/); await stepShot(page, 5);              // step 5 / 4
    await expand(page); expect(await hasBillTo(page)).toBeTruthy(); await expect(BT(page)).toContainText(D || /This customer/i); await expect(BT(page)).not.toContainText(Pk); await stepShot(page, 6);   // step 6 / 5
  });

  test('10000829 · Changing to an internal customer removes the Bill To, even one picked by hand @c10000829', async ({ s, page }) => {
    const F = nm('BT-S15-4 Fleet'), P = nm('BT-S15-4 Payer'), I = nm('BT-S15-4 Internal Shop'); const f = await cust(s, F, { unit: 'BT-S15-4 Unit' }); const p = await cust(s, P); await cust(s, I, { internal: true, withContact: true });
    const W = await workOrderAt(s, f.id, f.a!); await billTo(s, W.id, p.id); await approve(s, W.id);
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(F); await stepShot(page, 1);                                                           // step 1
    await expand(page); await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                                                              // step 2
    await card(page).getByText(F).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click({ force: true }); await page.waitForTimeout(2500);
    const d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 3);                                                                                       // step 3
    const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(I); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: I }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const o = page.locator('.q-menu:visible .q-item').first(); if (await o.count()) { await o.click(); await page.waitForTimeout(1500); } else await page.keyboard.press('Escape'); }
    await expect(cf).toContainText(I); await stepShot(page, 4);                                                                                                         // step 4
    await d.getByRole('button', { name: /update customer/i }).last().click(); await page.waitForTimeout(3500); await stepShot(page, 5);                                // step 5
    for (let i = 0; i < 2; i++) { const cfm = page.locator('.q-dialog:visible'); if (await cfm.count()) { await cfm.last().locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update|Update Customer)\s*$/i }).last().click().catch(() => {}); await page.waitForTimeout(3000); } }
    await openJob(page, W.id); await expect(card(page)).toContainText(I);
    await expand(page); await expect(card(page)).toContainText('Authorizer'); expect(await hasBillTo(page), 'no Bill To after the change').toBeFalsy(); await stepShot(page, 6);   // step 6
  });

  test('10000830 · An internal customer is never offered in the Bill To list @c10000830', async ({ s, page }) => {
    const key = nm('BT-S15-5'), F = `${key} Fleet`, P = `${key} Payer`, I = `${key} Internal Shop`; const f = await cust(s, F, { unit: 'BT-S15-5 Unit' }); await cust(s, P); await cust(s, I, { internal: true });
    const W = await workOrderAt(s, f.id, f.a!);
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(F); await stepShot(page, 1);                                                           // step 1
    await expand(page); await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                               // step 2
    await BT(page).click(); await page.waitForTimeout(1500); await BT(page).locator('input').fill(key); await page.waitForTimeout(2800); await stepShot(page, 3);      // step 3
    const items = await menuItems(page); expect(items[0]).toContain(F); expect(items[0]).toMatch(/this customer/i);
    expect(items.some((t) => t.includes(P))).toBeTruthy(); expect(items.some((t) => t.includes(I)), 'internal customer not listed').toBeFalsy();
    await page.keyboard.press('Escape');
  });

  test('10000831 · Billing a payer does not make a billable work order internal @c10000831', async ({ s, page }) => {
    const F = nm('BT-S15-6 Fleet'), P = nm('BT-S15-6 Payer'); const f = await cust(s, F, { unit: 'BT-S15-6 Unit' }); await cust(s, P);
    const W = await workOrderAt(s, f.id, f.a!); await approve(s, W.id);
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(F); await stepShot(page, 1);                                                           // step 1
    await expand(page); await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                               // step 2
    await pickBillTo(page, P); await expect(BT(page)).toContainText(P); await stepShot(page, 3);                                                                        // step 3
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); await expect(page.locator('body')).toContainText(F); await stepShot(page, 4);                                // step 4
    await expand(page); expect(await hasBillTo(page)).toBeTruthy(); await expect(BT(page)).toContainText(P); await expect(card(page)).toContainText(F); await stepShot(page, 5);   // step 5
  });

  // The manual case carries "AUTOMATION: HOLD - runs only when Internal Work Orders ships with Bill To"; it ships together on this build (passed by hand 10 Dec).
  test('10005187 · Bill Invoices To in Edit Customer never offers an internal customer @c10005187', async ({ s, page }) => {
    const key = nm('BT-S15-7'), F = `${key} Fleet`, P = `${key} Payer`, I = `${key} Internal Shop`; const f = await cust(s, F); await cust(s, P); await cust(s, I, { internal: true });
    await openCustomer(page, f.id); await expect(page.locator('main')).toContainText(F); await stepShot(page, 1);                                                     // step 1
    await openEdit(page); const bit = dlg(page).locator('label').filter({ hasText: /^\s*Bill Invoices To/ }).first(); await expect(bit).toContainText(/This customer/i); await stepShot(page, 2);   // step 2
    await bit.click(); await page.waitForTimeout(1500); await bit.locator('input').fill(key); await page.waitForTimeout(2800); await stepShot(page, 3);                // step 3
    const items = await menuItems(page); expect(items.some((t) => t.includes(P))).toBeTruthy(); expect(items.some((t) => t.includes(I)), 'internal customer not listed').toBeFalsy();
    await page.keyboard.press('Escape'); await page.waitForTimeout(600); await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 4);   // step 4
  });

  for (const [cid, title, kind] of [
    ['10005911', 'Making a payer internal is refused while it is another customer\'s default', 'default'],
    ['10005912', 'Making a payer internal is refused while it bills an open work order', 'wo'],
    ['10005923', 'Making a payer internal is refused while it bills an open part sale', 'ps'],
    ['10005924', 'A payer billed only on an invoiced work order can be made internal', 'invoiced'],
  ] as const) test(`${cid} · ${title} @c${cid}`, async ({ s, page }) => {
    const n = { default: 'BT-S15-8', wo: 'BT-S15-9', ps: 'BT-S15-10', invoiced: 'BT-S15-11' }[kind]; const P = nm(`${n} Payer`), F = nm(`${n} ${kind === 'default' ? 'Branch' : 'Fleet'}`);
    const p = await cust(s, P); let job: { id: string; ps?: boolean } | null = null;
    if (kind === 'default') await cust(s, F, { payer: p.id });
    else if (kind === 'ps') { const f = await cust(s, F, { withContact: true }); const J = await partSale(s, f.id); await billTo(s, J.id, p.id); job = { id: J.id, ps: true }; }
    else { const f = await cust(s, F, { unit: `${n} Unit` }); const W = await workOrderAt(s, f.id, f.a!); await billTo(s, W.id, p.id); if (kind === 'invoiced') { await makeComplete(s, W.id); await invoiceWO(s, W.id); } job = { id: W.id }; }
    await openCustomer(page, p.id); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                                     // step 1
    if (kind === 'default') await expect(paysFor(page).locator('xpath=..')).toContainText('1');
    await openEdit(page); expect(await ticked(page), 'Internal customer not ticked').toBeFalsy(); await stepShot(page, 2);                                              // step 2
    await intBox(page).click(); await page.waitForTimeout(1200); expect(await ticked(page)).toBeTruthy(); await stepShot(page, 3);                                      // step 3
    await dlg(page).getByRole('button', { name: /^save$/i }).last().click(); await page.waitForTimeout(1500); const t = await toasts(page); await stepShot(page, 4);  // step 4
    if (kind === 'invoiced') {
      expect(t).not.toMatch(/Bill To for other customers/); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
      await openEdit(page); expect(await ticked(page), 'now internal').toBeTruthy(); await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 5);   // steps 5–6
      await openJob(page, job!.id); await expect(page.locator('body')).toContainText(F); await expect(page.locator('body')).toContainText(/Invoiced|Paid/); await stepShot(page, 7);   // step 7
      await expand(page); await expect(BT(page)).toContainText(P); await stepShot(page, 8);                                                                             // step 8
      return;
    }
    expect(t).toContain(refusal(P)); await expect(page.locator('.q-dialog:visible')).toHaveCount(1);
    await page.waitForTimeout(1500); await closeX(page).catch(() => {});
    if (kind === 'default') {
      await openCustomer(page, p.id); await expect(paysFor(page).locator('xpath=..')).toContainText('1'); await stepShot(page, 5);                                     // step 5
      await openEdit(page); expect(await ticked(page), 'not saved as internal').toBeFalsy(); await closeX(page); await stepShot(page, 6);                               // step 6
      return;
    }
    await openJob(page, job!.id, job!.ps); await expect(page.locator('body')).toContainText(F); await stepShot(page, 5);                                               // step 5
    await expand(page); await expect(BT(page)).toContainText(P); await stepShot(page, 6);                                                                               // step 6
  });
});

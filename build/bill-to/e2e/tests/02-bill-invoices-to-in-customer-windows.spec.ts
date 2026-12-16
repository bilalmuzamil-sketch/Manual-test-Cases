// 02 · Bill Invoices To in New Customer and Edit Customer (and Address 2) — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9 Dec 2026, run62/s02.mjs) before it was automated (Rule 115).
// Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 2 — quoted in the manual case.
// 10000653 and 10000654 run AS a staff member whose role lacks 'View and Manage AP/AR Data' (fixtures/roles.ts).
// TRAPS encoded below:
//  - A "hidden" Address 2 is NOT display:none: it stays in the page inside a 1x1 clipped wrapper (class address-2--collapsed, aria-hidden="true"),
//    so Playwright's toBeHidden() says "visible". Shown/hidden is read the way a person (and a screen reader) meets it: the "Address 2" text box
//    by its accessible role — present when shown, absent while collapsed (probed 15 Dec 2026, sv12289 v26.50.1-6506083).
//  - After Save, New Customer opens a "New Contact" window for the new customer; closing it (x, then confirm) is part of "the window closes".
//  - The field reads "This Customer" (capital C) while the case says "This customer" — capitalisation only, compared case-insensitively (03-RUN-CHECK §label).
//  - Layout checks compare label positions inside the window before/after; a hidden Address 2 sits at a stale position, so it is left out.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, call, nm, paddedNames } from '../fixtures/api.js';
import { openCustomer, dlg, menuItems, bitLine, changeLink, counterSale, norm } from '../fixtures/ui.js';
import { APP } from '../fixtures/boot.js';
import { asUser } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*(\\$\\s*)?' + label) }).first();   // "$ Credit Limit" carries a $ icon first
const help = (page: Page) => dlg(page).locator('text=/New work orders and part sales bill to this customer/').first();
const HELP = "New work orders and part sales bill to this customer. Existing ones don't change.";
const plusBtn = (page: Page) => dlg(page).locator('button, i').filter({ hasText: /^add$/ }).first();
const a2input = (page: Page) => dlg(page).getByRole('textbox', { name: 'Address 2', exact: true });
const xBtn = (page: Page) => fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first();
const items = (page: Page) => page.locator('.q-menu:visible .q-item');
async function settle(page: Page) { for (let i = 0; i < 20; i++) { if (!(await dlg(page).locator('.q-spinner, .q-btn--loading').count().catch(() => 0))) break; await page.waitForTimeout(500); } await page.waitForTimeout(800); }
async function openEdit(page: Page, id?: string) { if (id) await openCustomer(page, id); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('Edit Customer'); }
async function newCustomer(page: Page) { await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(2500); await page.getByRole('button', { name: /new customer/i }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('New Customer'); }
/** Close the window with its x (the case's "Cancel"); confirm "close this dialog?" when asked. */
async function closeX(page: Page) {
  await dlg(page).locator('i, button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(1200);
  const cf = page.locator('.q-dialog:visible').filter({ hasText: 'Are you sure you want to close this dialog?' });
  if (await cf.count()) { await cf.getByRole('button', { name: /^(yes|close|ok|confirm|discard)/i }).first().click(); await page.waitForTimeout(1000); }
}
const fieldOrder = (page: Page) => dlg(page).locator('label').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
/** Bill Invoices To sits after Credit Limit and before Sales Representative when those show; otherwise right after Country (PRD S2). */
function expectPlace(order: string[]) {
  const i = order.findIndex((t) => /^Bill Invoices To/.test(t)), cl = order.findIndex((t) => /Credit Limit/.test(t)), sr = order.findIndex((t) => /^Sales Representative/.test(t)), co = order.findIndex((t) => /^Country/.test(t));
  expect(i, 'Bill Invoices To is in the window').toBeGreaterThan(-1);
  if (cl > -1 && sr > -1) { expect(i, 'after Credit Limit').toBe(cl + 1); expect(sr, 'before Sales Representative').toBe(i + 1); } else expect(i, 'right after Country').toBe(co + 1);
}
const layout = (page: Page) => dlg(page).evaluate((d) => { const out: Record<string, [number, number]> = {}; for (const l of d.querySelectorAll('label, button')) { const el = l as HTMLElement; const t = el.innerText.replace(/\s+/g, ' ').trim().split(' ').slice(0, 3).join(' '); if (!t || /^Address 2/.test(t) || t === 'close') continue; const r = el.getBoundingClientRect(); if (!r.width) continue; out[t] = [Math.round(r.x), Math.round(r.y)]; } return out; });
const moved = (a: Record<string, [number, number]>, b: Record<string, [number, number]>, keys?: string[]) => (keys || Object.keys(a)).filter((k) => a[k] && b[k] && (Math.abs(a[k][0] - b[k][0]) > 1 || Math.abs(a[k][1] - b[k][1]) > 1)).map((k) => `${k} ${a[k]}→${b[k]}`);
async function pickBit(page: Page, typed: string, option: string) { await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(1500); await fld(page, 'Bill Invoices To').locator('input').fill(typed); await page.waitForTimeout(2200); await items(page).filter({ hasText: option }).first().click(); await page.waitForTimeout(900); }

test.describe('02 · Bill Invoices To in New Customer and Edit Customer', () => {

  test('10000642 · New Customer offers Bill Invoices To and saves the pick with the window Save @c10000642', async ({ s, page }) => {
    const quill = nm('BT-S2-1 Quillfeather Haulage'), lone = nm('BT-S2-1 Lone Star Fleet Services'); await customer(s, quill);
    await newCustomer(page); await stepShot(page, 1);                                                                                                               // step 1
    await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); await expect(help(page)).toHaveCount(0); expectPlace(await fieldOrder(page));
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); await stepShot(page, 2);                                                         // step 2
    let list = await menuItems(page); expect(list[0]).toBe('New customer (this customer)');
    const pad = await paddedNames(s); const az = list.slice(1).filter((t) => !pad.has(norm(t))).slice(0, 5).map((t) => t.toLowerCase());  // stored-with-leading-space names left out of the order check (Staging data) expect(az, 'customers A to Z').toEqual([...az].sort((x, y) => x.localeCompare(y)));
    await page.keyboard.press('Escape'); await page.waitForTimeout(500);
    await fld(page, 'Name').locator('input').fill(lone); await expect(fld(page, 'Name').locator('input')).toHaveValue(lone); await stepShot(page, 3);           // step 3
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); list = await menuItems(page); await stepShot(page, 4);                          // step 4
    expect(list[0]).toBe(`${lone} (this customer)`);
    await fld(page, 'Bill Invoices To').locator('input').fill(quill); await page.waitForTimeout(2200); list = await menuItems(page); await stepShot(page, 5);       // step 5 (typed the stamped name so only our record matches)
    expect(list[0]).toBe(`${lone} (this customer)`); expect(list.slice(1)).toEqual([quill]);
    await items(page).filter({ hasText: quill }).first().click(); await page.waitForTimeout(1000); await stepShot(page, 6);                                        // step 6
    await expect(page.locator('.q-menu:visible')).toHaveCount(0); await expect(fld(page, 'Bill Invoices To')).toContainText(quill);
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(4000); await stepShot(page, 7);                                   // steps 7–8 (Name is the only required field)
    if (/New Contact/.test(norm(await dlg(page).innerText().catch(() => '')))) await closeX(page);
    await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
    const r = await call(s, '/api/customers?pagination%5BrowsPerPage%5D=10&search=' + encodeURIComponent(lone)); const id = (r.j?.data?.collection || []).find((x: any) => x.name === lone)?.id;
    expect(id, 'the new customer was created').toBeTruthy();
    await openCustomer(page, id); await stepShot(page, 9);                                                                                                          // step 9
    await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(quill); await expect(changeLink(page)).toBeVisible();
    await openEdit(page); await stepShot(page, 10);                                                                                                                  // step 10
    await expect(fld(page, 'Bill Invoices To')).toContainText(quill); await expect(help(page)).toHaveText(HELP);
    await closeX(page);
  });

  test('10000644 · Edit Customer shows Bill Invoices To, keeps it on Cancel and saves it on Save @c10000644', async ({ s, page }) => {
    const payer = nm('BT-S2-3 Payer'), branch = nm('BT-S2-3 Branch'); await customer(s, payer); const b = await customer(s, branch);
    await openCustomer(page, b); await stepShot(page, 1);                                                                                                           // steps 1–2
    await expect(page.locator('text=/^\\s*Contacts\\s*$/').first()).toBeVisible(); await expect(bitLine(page)).toHaveCount(0);
    const card = () => page.evaluate(() => { const c = document.querySelector('main .q-card') || document.querySelector('main')!; const out: Record<string, [number, number]> = {}; for (const e of c.querySelectorAll('div, span, p')) { if (e.children.length) continue; const t = (e as HTMLElement).innerText.trim(); if (!t || out[t]) continue; const r = e.getBoundingClientRect(); out[t] = [Math.round(r.x), Math.round(r.y)]; } return out; });
    const before = await card();
    await openEdit(page); await stepShot(page, 3);                                                                                                                  // step 3
    await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); expectPlace(await fieldOrder(page)); await expect(help(page)).toHaveText(HELP);
    await pickBit(page, payer, payer); await expect(fld(page, 'Bill Invoices To')).toContainText(payer); await stepShot(page, 4);                                // step 4
    await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await expect(bitLine(page)).toHaveCount(0); await stepShot(page, 5);       // step 5
    await openEdit(page); await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); await stepShot(page, 6);                                    // step 6
    await pickBit(page, payer, payer); await expect(fld(page, 'Bill Invoices To')).toContainText(payer); await stepShot(page, 7);                                // step 7
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 8);    // step 8
    await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(payer); await expect(changeLink(page)).toBeVisible();
    const after = await card(), yBit = (await bitLine(page).boundingBox())!.y;
    for (const k of Object.keys(before)) { if (!after[k]) continue; const above = before[k][1] < yBit;
      if (above) expect(after[k], `"${k}" (above the new line) did not move`).toEqual(before[k]);
      else { expect(after[k][0], `"${k}" kept its left-right place`).toBe(before[k][0]); expect(after[k][1], `"${k}" moved down, below the new line`).toBeGreaterThan(before[k][1]); } }
    await openEdit(page); await expect(fld(page, 'Bill Invoices To')).toContainText(payer); await expect(help(page)).toHaveText(HELP); await stepShot(page, 9);     // step 9
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(1200); await fld(page, 'Bill Invoices To').locator('input').fill(`BT-S2-3 `); await page.waitForTimeout(400);
    await fld(page, 'Bill Invoices To').locator('input').fill(branch.replace('Branch', '').trim().replace(/ \d+$/, '')); await page.waitForTimeout(2200); await stepShot(page, 10);   // step 10: "BT-S2-3"
    const list = await menuItems(page); expect(list[0]).toBe(`${branch} (this customer)`); expect(list.indexOf(payer), 'Payer listed below, not moved to the top').toBeGreaterThan(0);
    const hl = await page.locator('.q-menu:visible .q-item--active, .q-menu:visible .q-manual-focusable--focused, .q-menu:visible [aria-selected=true]').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.trim()));
    expect(hl, 'the current pick is highlighted').toContain(payer);
    await page.keyboard.press('Escape'); await closeX(page);
  });

  test('10000649 · New Customer hides an empty Address 2 behind a + and the x clears and hides it @c10000649', async ({ page }) => {
    await newCustomer(page); await stepShot(page, 1);                                                                                                               // step 1
    await expect(fld(page, 'Address 1')).toBeVisible(); await expect(plusBtn(page)).toBeVisible(); await expect(a2input(page)).toHaveCount(0);
    await plusBtn(page).hover(); await expect(page.locator('.q-tooltip:visible')).toHaveText('Add Address 2'); await stepShot(page, 2);                           // step 2
    await plusBtn(page).click(); await expect(a2input(page)).toBeVisible(); await expect(a2input(page)).toHaveValue(''); await expect(xBtn(page)).toBeVisible(); await stepShot(page, 3);   // step 3
    await a2input(page).fill('BT-S2-4 Suite 12'); await expect(a2input(page)).toHaveValue('BT-S2-4 Suite 12'); await stepShot(page, 4);                          // step 4
    await xBtn(page).hover(); await expect(page.locator('.q-tooltip:visible')).toHaveText('Remove Address 2'); await stepShot(page, 5);                           // step 5
    await xBtn(page).click(); await expect(a2input(page)).toHaveCount(0); await expect(plusBtn(page)).toBeVisible(); await stepShot(page, 6);                       // step 6
    await plusBtn(page).click(); await expect(a2input(page)).toBeVisible(); await expect(a2input(page)).toHaveValue(''); await stepShot(page, 7);                 // step 7
    await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 8);                                                   // step 8
  });

  test('10000650 · Removing Address 2 in Edit Customer saves nothing until Save @c10000650', async ({ s, page }) => {
    const name = nm('BT-S2-5 Addressed'); const c = await customer(s, name, null, { address_2: 'BT-S2-5 Unit 7' });
    await openEdit(page, c); await expect(a2input(page)).toHaveValue('BT-S2-5 Unit 7'); await expect(xBtn(page)).toBeVisible(); await stepShot(page, 1);         // step 1
    await xBtn(page).click(); await expect(a2input(page)).toHaveCount(0); await expect(plusBtn(page)).toBeVisible(); await stepShot(page, 2);                       // step 2
    await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 3);                                                   // step 3
    await openEdit(page); await expect(a2input(page)).toHaveValue('BT-S2-5 Unit 7'); await stepShot(page, 4);                                                     // step 4
    await xBtn(page).click(); await expect(a2input(page)).toHaveCount(0); await expect(plusBtn(page)).toBeVisible(); await stepShot(page, 5);                       // step 5
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 6);    // step 6
    await openEdit(page); await stepShot(page, 7);                                                                                                                  // step 7
    await expect(fld(page, 'Address 1').locator('input')).toHaveValue('1 Test Street'); await expect(a2input(page)).toHaveCount(0); await expect(plusBtn(page)).toBeVisible();
    await closeX(page);
  });

  test('10000652 · Edit Customer shows Address 2 when only Address 2 holds a value @c10000652', async ({ s, page }) => {
    const c = await customer(s, nm('BT-S2-6 Rear Lot'), null, { address_1: null, address_2: 'BT-S2-6 Yard Gate' });
    await openEdit(page, c); await stepShot(page, 1);                                                                                                               // step 1
    await expect(fld(page, 'Address 1').locator('input')).toHaveValue(''); await expect(a2input(page)).toHaveValue('BT-S2-6 Yard Gate'); await expect(xBtn(page)).toBeVisible();
    await closeX(page);
  });

  test('10000655 · Neither customer window offers Counter Sale in Bill Invoices To @c10000655', async ({ s, page }) => {
    const reg = nm('BT-S2-8 Regular'); const c = await customer(s, reg); const cs = await counterSale(s);
    await openEdit(page, c); await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); await expect(help(page)).toHaveText(HELP); await stepShot(page, 1);   // step 1
    // positive control: the list does search — a real customer typed the same way IS listed
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(1000); await fld(page, 'Bill Invoices To').locator('input').fill(reg); await page.waitForTimeout(2200);
    expect(await menuItems(page), 'control: typing a name lists matches').toContain(`${reg} (this customer)`);
    await fld(page, 'Bill Invoices To').locator('input').fill(cs.name); await page.waitForTimeout(2200); await stepShot(page, 2);                                 // step 2
    let list = await menuItems(page); expect(list[0]).toBe(`${reg} (this customer)`); expect(list.some((t) => t === cs.name || t.startsWith(cs.name + ' ')), 'Counter Sale not listed').toBeFalsy();
    await page.keyboard.press('Escape'); await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 3);              // step 3
    await newCustomer(page); await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); await stepShot(page, 4);                                // step 4
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(1000); await fld(page, 'Bill Invoices To').locator('input').fill(cs.name); await page.waitForTimeout(2200); await stepShot(page, 5);   // step 5
    list = await menuItems(page); expect(list[0]).toBe('New customer (this customer)'); expect(list.some((t) => t === cs.name || t.startsWith(cs.name + ' ')), 'Counter Sale not listed').toBeFalsy();
    await page.keyboard.press('Escape'); await closeX(page); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await stepShot(page, 6);              // step 6
  });

  test('10001729 · New Customer: fields stay put when Address 2 or the list opens @c10001729', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const payer = nm('BT-S2-9 Payer'); await customer(s, payer);
    await newCustomer(page); await expect(a2input(page)).toHaveCount(0); await expect(plusBtn(page)).toBeVisible(); await expect(fld(page, 'Bill Invoices To')).toContainText(/This customer/i); await stepShot(page, 1);   // step 1
    const L0 = await layout(page); await stepShot(page, 2);                                                                                                         // step 2: the "screenshot"
    const top = Object.keys(L0).filter((k) => L0[k][1] <= L0['Address 1 add']?.[1] || /^Name|^Phone|^Address 1/.test(k));
    await plusBtn(page).click(); await expect(a2input(page)).toBeVisible(); await stepShot(page, 3);                                                               // step 3
    const L3 = await layout(page); expect(moved(L0, L3, top), 'Address 1 and every field above it stay put').toEqual([]);
    for (const k of Object.keys(L0)) if (L3[k]) expect(L3[k][0], `${k} did not move left or right`).toBe(L0[k][0]);
    await xBtn(page).click(); await expect(a2input(page)).toHaveCount(0); expect(moved(L0, await layout(page)), 'all back in place').toEqual([]); await stepShot(page, 4);   // step 4
    const N = 'BT-S2-9-NorthernPlainsHeavyTruckandTrailerRepairServicesWest'; await stepShot(page, 5);                                                             // step 5 (Rule 142 long no-space name)
    await fld(page, 'Name').locator('input').fill(N); const shown = await fld(page, 'Name').locator('input').inputValue(); expect(N.startsWith(shown) && shown.length > 20).toBeTruthy();
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); await stepShot(page, 6);                                                         // step 6
    expect(moved(L0, await layout(page)), 'the list does not push any field or Save').toEqual([]);
    const r0 = await items(page).first().evaluate((e) => ({ t: (e as HTMLElement).innerText.trim(), sw: e.scrollWidth, cw: e.clientWidth, b: e.getBoundingClientRect().bottom }));
    expect(r0.t).toBe(`${shown} (this customer)`); expect(r0.sw, 'the first row stays inside its row').toBeLessThanOrEqual(r0.cw + 1);
    const r1 = await items(page).nth(1).boundingBox(); expect(r1!.y, 'the row under it is not overlapped').toBeGreaterThanOrEqual(r0.b - 1);
    await page.keyboard.press('Escape'); await page.waitForTimeout(400);
    const S = `BT-S2-9 A&B "Fleet" O'Neil <3> & Sons`; await fld(page, 'Name').locator('input').fill(S); await expect(fld(page, 'Name').locator('input')).toHaveValue(S); await stepShot(page, 7);   // step 7
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); expect((await menuItems(page))[0]).toBe(`${S} (this customer)`); await stepShot(page, 8);   // step 8
    await fld(page, 'Bill Invoices To').locator('input').fill(payer); await page.waitForTimeout(2200); await stepShot(page, 9);                                   // step 9
    expect((await menuItems(page)).slice(1)).toEqual([payer]); expect(moved(L0, await layout(page), ['Save']), 'Save stays put').toEqual([]);
    await items(page).filter({ hasText: payer }).first().click(); await page.waitForTimeout(1000); await stepShot(page, 10);                                        // step 10
    await expect(fld(page, 'Bill Invoices To')).toContainText(payer); expect(moved(L0, await layout(page)), 'nothing moved').toEqual([]);
    await closeX(page);
  });

  test('10005312 · Counter Sale Edit Customer window has no Bill Invoices To field @c10005312', async ({ s, page }) => {
    const cs = await counterSale(s);
    await openEdit(page, cs.id); await stepShot(page, 1);                                                                                                           // step 1
    await expect(fld(page, 'Name').locator('input')).toHaveValue(cs.name);
    await expect(fld(page, 'Credit Limit')).toBeVisible();          // positive control: the place where it would be is on screen
    await expect(fld(page, 'Bill Invoices To')).toHaveCount(0); await expect(help(page)).toHaveCount(0);
    const order = await fieldOrder(page); const cl = order.findIndex((t) => /Credit Limit/.test(t));
    expect(order[cl + 1], 'no gap: Credit Limit is followed directly by Sales Representative').toMatch(/^Sales Representative/);
    await closeX(page);
  });

  // 10000653 / 10000654 — AS a staff member whose role lacks 'View and Manage AP/AR Data' (fixtures/roles.ts). That role also hides Credit Terms and
  // Credit Limit, so "no gap" is read as: Country is followed directly by Sales Representative, one row apart (a field row is 56–72 px at 1440 wide).
  const noGap = async (q: Page) => { const d = dlg(q); const y = async (re: RegExp) => (await d.locator('label').filter({ hasText: re }).first().boundingBox())!.y;
    const order = await fieldOrder(q); const co = order.findIndex((t) => /^Country/.test(t)); expect(order[co + 1], 'Country is followed directly by Sales Representative').toMatch(/^Sales Representative/);
    expect((await y(/^\s*Sales Representative/)) - (await y(/^\s*Country/)), 'no empty gap between them').toBeLessThanOrEqual(80); };

  test('10000653 · Without AP/AR Data access New Customer has no Bill Invoices To field @c10000653', async ({ s }) => {
    await asUser(s, 'noapar', async (q) => {
      await q.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(3500);
      await q.getByRole('button', { name: /new customer/i }).first().click(); await q.waitForTimeout(3000);                             // step 1
      await expect(dlg(q)).toContainText('New Customer'); await expect(fld(q, 'Name')).toBeVisible(); await expect(fld(q, 'Address 1')).toBeVisible();
      await expect(fld(q, 'Bill Invoices To')).toHaveCount(0); await noGap(q);
      await closeX(q);
    });
  });

  test('10000654 · Without AP/AR Data access Edit Customer hides the field and keeps the default @c10000654', async ({ s }) => {
    const payer = nm('BT-S2-7 Payer'), branch = nm('BT-S2-7 Branch'); const p = await customer(s, payer); const b = await customer(s, branch, p);   // set by the Admin
    await asUser(s, 'noapar', async (q) => {
      await openCustomer(q, b);                                                                                                               // step 1
      await expect(q.locator('main')).toContainText(branch); await expect(bitLine(q)).toBeVisible(); await expect(q.locator('main')).toContainText(payer);
      await expect(q.getByText('Change', { exact: true })).toHaveCount(0);
      await q.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await q.waitForTimeout(3000); await settle(q);             // step 2
      await expect(fld(q, 'Address 1')).toBeVisible(); await expect(fld(q, 'Bill Invoices To')).toHaveCount(0); await expect(help(q)).toHaveCount(0); await noGap(q);
      await fld(q, 'Address 1').locator('input').fill('BT-S2-7 Depot Road'); await expect(fld(q, 'Address 1').locator('input')).toHaveValue('BT-S2-7 Depot Road');   // step 3
      await dlg(q).getByRole('button', { name: /^save$/i }).click(); await expect(q.locator('.q-dialog:visible')).toHaveCount(0);           // step 4
      await expect(q.locator('main')).toContainText('BT-S2-7 Depot Road'); await expect(bitLine(q)).toBeVisible(); await expect(q.locator('main')).toContainText(payer);
    });
    // and read back as the Admin: the saved default is still there
    const v = await call(s, '/api/customers/view/' + b); const co = v.j?.data?.company || v.j?.data || {};
    expect(co.default_bill_to_company_id, 'saving as the restricted user kept the default').toBe(p);
  });
});

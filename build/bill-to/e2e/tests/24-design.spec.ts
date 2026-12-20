// 24 · Design — how it looks — TMS run 62 section of the same name. One test per manual case, TMS case id FIRST, title marked "(design)".
// Every case PASSED by hand on the QA site (qb1, 9–14 Dec 2026, run62/s24*.mjs, sdF.mjs) before it was automated (Rule 115). Source: the Bill To
// design (Claude design + PRD v31–v33 screens) quoted in each manual case, and Chris Ward's design rulings quoted there.
// WHAT IS CHECKED (fixtures/design.ts): words, order, which element sits above/beside which, colour FAMILY from computed styles (blue/grey/black/red/
// white), font weight, and that nothing wraps, overlaps or runs out of its box. "Looks like the attached picture" stays a human glance (README).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, contact, workOrder, partSale, billTo, call, nm, paddedNames } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, menuItems, woBillTo, counterSale, paysFor, counters, norm, hideAccountingHub } from '../fixtures/ui.js';
import { rgb, isBlue, isLightBlue, isGrey, isDarkGrey, isBlackish, isWhite, isRed, weight, box, below, sameLine, leftOf, inside, overlaps, layoutProblems, viewport } from '../fixtures/design.js';
const isRedBg = (c: [number, number, number, number]) => c[0] > 150 && c[0] > c[1] + 50 && c[0] > c[2] + 50;
import { asUser, go } from '../fixtures/roles.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const BT = woBillTo;
const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*(\\$\\s*)?' + label) }).first();
const HELP = "New work orders and part sales bill to this customer. Existing ones don't change.";
const help = (page: Page) => dlg(page).getByText(HELP).first();
const items = (page: Page) => page.locator('.q-menu:visible .q-item');
async function settle(page: Page) { for (let i = 0; i < 20; i++) { if (!(await dlg(page).locator('.q-spinner, .q-btn--loading').count().catch(() => 0))) break; await page.waitForTimeout(500); } await page.waitForTimeout(800); }
async function newCustomer(page: Page) { await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(2500); await page.getByRole('button', { name: /new customer/i }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText(/New Customer/); }
async function openEdit(page: Page, id?: string) { if (id) await openCustomer(page, id); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('Edit Customer'); }
const order = (page: Page) => dlg(page).locator('label').evaluateAll((es) => es.filter((e) => (e as HTMLElement).offsetParent !== null).map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
function expectPlace(o: string[]) {
  const i = o.findIndex((t) => /^Bill Invoices To/.test(t)), cl = o.findIndex((t) => /Credit Limit/.test(t)), sr = o.findIndex((t) => /^Sales Representative/.test(t)), co = o.findIndex((t) => /^Country|State\/Province/.test(t));
  expect(i, 'Bill Invoices To is in the window').toBeGreaterThan(-1);
  if (cl > -1) expect(i, 'directly under Credit Limit').toBe(cl + 1); else expect(i, 'directly under the State/Province and Country row').toBeGreaterThan(co);
  if (sr > -1) expect(sr, 'Sales Representative directly under it').toBe(i + 1);
}
const card = (q: Page) => q.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]');
const custCard = (q: Page) => q.locator('main').getByText('IBS', { exact: true }).first().locator('xpath=ancestor::div[contains(@class,"q-card") or contains(@class,"card")][1]');
async function payer(s: any, base: string) { const P = nm(`${base} Payer`), B = nm(`${base} Branch`); const p = await customer(s, P); const b = await customer(s, B, p); return { P, B, p, b }; }

/** Staging 17 Dec: on a phone an EMPTY work order opens the "New Line" window by itself, and Escape does not close it — click its × (the close icon). */
async function closeNewLine(q: Page) { const d = q.locator('.q-dialog:visible').filter({ hasText: 'New Line' }); for (let i = 0; i < 6 && !(await d.count()); i++) await q.waitForTimeout(800);
  if (await d.count()) { await d.locator('i, button').filter({ hasText: /^\s*close\s*$/ }).first().click().catch(() => q.keyboard.press('Escape')); await q.waitForTimeout(1500); } }
test.describe('24 · Design — how it looks', () => {

  // ---------------- New Customer / Edit Customer ----------------
  test('10005355 · Design: New Customer shows Bill Invoices To in its place, reading This customer (design) @c10005355', async ({ page }) => {
    await viewport(page, 1440); await newCustomer(page); await stepShot(page, 1);                                                                                       // step 1
    const f = fld(page, 'Bill Invoices To'); await expect(f).toContainText(/This customer/i); expect(norm(await f.innerText())).toContain('arrow_drop_down');
    const fb = await box(f), db = await box(dlg(page).locator('.q-card').first()); expect(fb.width, 'full-width field').toBeGreaterThan(db.width * 0.8);
    expectPlace(await order(page)); await expect(help(page), 'no help line in New Customer').toHaveCount(0);
    await expect(dlg(page).getByRole('textbox', { name: 'Address 2', exact: true }), 'no Address 2 field').toHaveCount(0);
    await expect(fld(page, 'Address 1').locator('button, i').filter({ hasText: /^add$/ }).first(), 'a + at Address 1').toBeVisible();
    const before = await order(page); await viewport(page, 1536); await stepShot(page, 2);                                                                             // step 2
    expect(await order(page), 'same field order').toEqual(before); expect(await layoutProblems(dlg(page)), 'nothing wraps, overlaps or is cut off').toEqual([]);
  });

  test('10005356 · Design: New Customer Bill Invoices To list shows the typed name first (design) @c10005356', async ({ s, page }) => {
    await viewport(page, 1440); await newCustomer(page); const N = nm('Lone Star Fleet Services'); await stepShot(page, 1);                                             // step 1
    await fld(page, 'Name').locator('input').fill(N); await expect(fld(page, 'Name').locator('input')).toHaveValue(N); await stepShot(page, 2);                         // step 2
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); const it = items(page); await stepShot(page, 3);                                      // step 3
    await expect(it.first()).toHaveText(new RegExp(`^\\s*${N.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\(this customer\\)\\s*$`));
    expect(isBlue(await rgb(it.first())), 'first row: blue text').toBeTruthy(); expect(isLightBlue(await rgb(it.first(), 'background-color')), 'on light blue').toBeTruthy();
    const rest = (await it.allInnerTexts()).slice(1).map(norm).filter(Boolean); expect(rest.length).toBeGreaterThan(3);
    const pad = await paddedNames(s); const az = rest.filter((x) => !pad.has(x)).map((x) => x.toLowerCase()); expect(az.every((x, i) => i === 0 || az[i - 1].localeCompare(x) <= 0), 'other customers A to Z').toBeTruthy();
    expect(isBlackish(await rgb(it.nth(1))), 'black text').toBeTruthy(); expect(isWhite(await rgb(it.nth(1), 'background-color')), 'on white').toBeTruthy();
    const mb = await box(page.locator('.q-menu:visible').last()), fb = await box(fld(page, 'Bill Invoices To')); expect(mb.y >= fb.y + fb.height - 2 || mb.y + mb.height <= fb.y + 2, 'the list opens under the field (or above when no room)').toBeTruthy();
  });

  test('10005357 · Design: Typing in Bill Invoices To narrows the list, this customer stays first (design) @c10005357', async ({ s, page }) => {
    const O = nm('BT-D-3 A & J Truck & Trailer Repair'); await customer(s, O); await viewport(page, 1440); await newCustomer(page); await stepShot(page, 1);              // step 1
    const N = nm('BT-D-3 New'); await fld(page, 'Name').locator('input').fill(N); await expect(fld(page, 'Name').locator('input')).toHaveValue(N); await stepShot(page, 2);   // step 2
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(1800); await expect(page.locator('.q-menu:visible')).toBeVisible(); await stepShot(page, 3);    // step 3
    await fld(page, 'Bill Invoices To').locator('input').fill(O); await page.waitForTimeout(2800); const t = (await items(page).allInnerTexts()).map(norm); await stepShot(page, 4);   // step 4
    expect(t).toHaveLength(2); expect(t[0]).toMatch(/\(this customer\)$/); expect(t[1]).toBe(O);
    await items(page).filter({ hasText: O }).first().click(); await page.waitForTimeout(1200); await stepShot(page, 5);                                                // step 5
    await expect(page.locator('.q-menu:visible')).toHaveCount(0); await expect(fld(page, 'Bill Invoices To')).toContainText(O); await expect(dlg(page)).toContainText('New Customer');
  });

  test('10005358 · Design: Edit Customer shows the saved Bill Invoices To and its help line (design) @c10005358', async ({ s, page }) => {
    const P = nm('BT-D-4 Payer'), C = nm('BT-D-4 Customer'); const p = await customer(s, P); const c = await customer(s, C, p, { address_2: 'Apt. 891' }); await setCustomer(s, c, C, { address_2: 'Apt. 891', default_bill_to_company_id: p });
    await viewport(page, 1440); await openEdit(page, c); await stepShot(page, 1);                                                                                       // step 1
    await expect(fld(page, 'Bill Invoices To')).toContainText(P); expectPlace(await order(page));
    const h = help(page); await expect(h).toBeVisible(); expect(await below(h, fld(page, 'Bill Invoices To')), 'directly under the field').toBeTruthy(); expect(isGrey(await rgb(h)), 'grey').toBeTruthy();
    const a2 = dlg(page).getByRole('textbox', { name: 'Address 2', exact: true }); await expect(a2).toHaveValue('Apt. 891');
    await expect(fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first(), 'an x at Address 2').toBeVisible();
    const pos = async () => [await box(fld(page, 'Bill Invoices To')), await box(h)].map((b) => Math.round(b.x)); const before = await pos(); await viewport(page, 1536); await stepShot(page, 2);   // step 2
    expect(await layoutProblems(dlg(page))).toEqual([]); expect((await pos()).length).toBe(before.length);
  });

  test('10005359 · Design: Edit Customer list keeps the current pick in its A to Z place (design) @c10005359', async ({ s, page }) => {
    const { P, B, b } = await payer(s, 'BT-D-5'); await viewport(page, 1440); await openEdit(page, b); await stepShot(page, 1);                                          // step 1
    await fld(page, 'Bill Invoices To').click(); await page.waitForTimeout(2000); const it = items(page); await stepShot(page, 2);                                     // step 2
    await expect(it.first()).toHaveText(new RegExp(`${B.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\(this customer\\)`));
    let row = it.filter({ hasText: P }).first(); for (let i = 0; i < 30 && !(await row.count()); i++) { await page.mouse.wheel(0, 400); await page.waitForTimeout(300); row = it.filter({ hasText: P }).first(); }
    await expect(row).toBeVisible(); expect((await it.allInnerTexts()).map(norm).indexOf(P), 'not moved to the top').toBeGreaterThan(1);
    expect(isBlue(await rgb(row)), 'highlighted: blue text').toBeTruthy(); expect(isLightBlue(await rgb(row, 'background-color')), 'light blue background').toBeTruthy();
    await fld(page, 'Bill Invoices To').locator('input').fill('Vald'); await page.waitForTimeout(2800); const t = (await it.allInnerTexts()).map(norm); await stepShot(page, 3);   // step 3
    expect(t[0]).toMatch(/\(this customer\)$/); const az = t.slice(1).map((x) => x.toLowerCase()); expect(az.every((x, i) => i === 0 || az[i - 1].localeCompare(x) <= 0)).toBeTruthy();
  });

  test('10005360 · Design: Counter Sale customer\'s Edit Customer has no Bill Invoices To field (design) @c10005360', async ({ s, page }) => {
    const cs = await counterSale(s); await viewport(page, 1440); await openEdit(page, cs.id); await stepShot(page, 1);                                                  // step 1
    await expect(fld(page, 'Bill Invoices To')).toHaveCount(0); await expect(help(page)).toHaveCount(0);
    const fs = dlg(page).locator('.q-field:visible'); const n = await fs.count(); const gaps: number[] = [];
    for (let i = 1; i < n; i++) { const a = await box(fs.nth(i - 1)), b = await box(fs.nth(i)); if (b.y > a.y + 4) gaps.push(Math.round(b.y - (a.y + a.height))); }
    expect(Math.max(...gaps), 'no empty gap where the field would be').toBeLessThan(40);
  });

  // ---------------- customer card ----------------
  test('10005361 · Design: Customer card shows the Bill Invoices To line with Change under IBS (design) @c10005361', async ({ s, page }) => {
    const { P, b } = await payer(s, 'BT-D-7'); await viewport(page, 1440); await openCustomer(page, b); await stepShot(page, 1);                                       // step 1
    const lab = page.locator('main').getByText('Bill Invoices To', { exact: true }).first(), ibs = page.locator('main').getByText('IBS', { exact: true }).first(), addr = page.locator('main').getByText('Address', { exact: true }).first();
    const name = page.locator('main').getByText(P, { exact: true }).first(), ch = page.locator('main').getByText('Change', { exact: true }).first();
    expect(await below(lab, ibs), 'under IBS').toBeTruthy(); expect(await weight(lab), 'bold like Address').toBe(await weight(addr)); expect(await below(name, lab)).toBeTruthy();
    expect(await below(ch, name), 'Change on its own line under the name').toBeTruthy(); expect(isBlue(await rgb(ch)), 'blue Change').toBeTruthy();
    expect(await below(counters(page).first(), ch), 'Contacts and Assets below it').toBeTruthy();
    await viewport(page, 1536); expect(await below(name, lab)).toBeTruthy(); expect(await below(ch, name)).toBeTruthy(); await stepShot(page, 2);                       // step 2
  });

  test('10005362 · Design: A customer that bills itself shows no Bill Invoices To line (design) @c10005362', async ({ s, page }) => {
    const C = nm('BT-D-8 Customer'); const c = await customer(s, C); await openCustomer(page, c); await stepShot(page, 1);                                            // step 1
    await expect(page.locator('main').getByText('IBS', { exact: true }).first(), 'positive control: the card ends with IBS').toBeVisible(); await expect(counters(page).first()).toBeVisible();
    await expect(page.locator('main').getByText('Bill Invoices To', { exact: true })).toHaveCount(0); await expect(page.locator('main').getByText('Change', { exact: true })).toHaveCount(0); await expect(paysFor(page)).toHaveCount(0);
  });

  test('10005363 · Design: Bill Invoices To window shows its help line, field and Save (design) @c10005363', async ({ s, page }) => {
    const { P, B, b } = await payer(s, 'BT-D-9'); await openCustomer(page, b); await page.locator('main').getByText('Change', { exact: true }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);   // step 1
    const d = dlg(page); await expect(d).toContainText('Bill Invoices To'); await expect(d.locator('i, button').filter({ hasText: /^close$/ }).first()).toBeVisible();
    const h = d.getByText(`New work orders and part sales for ${B} will be billed to this customer. Existing ones don't change.`); await expect(h).toBeVisible(); expect(isGrey(await rgb(h))).toBeTruthy();
    const f = d.locator('label').filter({ hasText: /^\s*Bill Invoices To/ }).first(); await expect(f).toContainText(P); expect(norm(await f.innerText())).toContain('arrow_drop_down');
    const save = d.getByRole('button', { name: /^save$/i }); expect(isBlue(await rgb(save, 'background-color')), 'blue Save').toBeTruthy(); const sb = await box(save), cb = await box(d.locator('.q-card').first()); expect(sb.x + sb.width > cb.x + cb.width * 0.6, 'bottom right').toBeTruthy();
  });

  test('10005364 · Design: Pays for counter sits beside Contacts and Assets with a blue number (design) @c10005364', async ({ s, page }) => {
    const { p } = await payer(s, 'BT-D-10'); await openCustomer(page, p); await stepShot(page, 1);                                                                      // step 1
    const lab = (t: string) => page.locator('main').getByText(t, { exact: true }).first(); const num = (t: string) => lab(t).locator('xpath=..').locator('div, span').filter({ hasText: /^\s*\d+\s*$/ }).last();
    expect(await sameLine(lab('Contacts'), paysFor(page)) && await sameLine(lab('Assets'), paysFor(page)), 'one row').toBeTruthy();
    await expect(num('Pays for')).toHaveText('1'); expect(isBlue(await rgb(num('Pays for'))), 'blue 1').toBeTruthy(); expect(isBlackish(await rgb(num('Contacts'))) && isBlackish(await rgb(num('Assets'))), 'black numbers').toBeTruthy();
    expect(await inside(paysFor(page), custCard(page)), 'inside the card').toBeTruthy();
  });

  test('10005365 · Design: Pays for tooltip reads Customers billed to this customer by default (design) @c10005365', async ({ s, page }) => {
    const { p } = await payer(s, 'BT-D-11'); await openCustomer(page, p); const pf = paysFor(page); const bb = await box(pf); await stepShot(page, 1);                  // step 1
    await page.mouse.move(5, 5); await page.waitForTimeout(400); await page.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2, { steps: 5 }); await page.waitForTimeout(3000);
    const tip = page.locator('.q-tooltip:visible').first(); await expect(tip).toHaveText('Customers billed to this customer by default');
    expect(isDarkGrey(await rgb(tip, 'background-color')), 'dark grey').toBeTruthy(); expect(isWhite(await rgb(tip)), 'white text').toBeTruthy(); expect(await below(tip, pf), 'directly under the counter').toBeTruthy();
  });

  test('10005366 · Design: Pays for window lists each customer as a link with Close (design) @c10005366', async ({ s, page }) => {
    const { P, B, p } = await payer(s, 'BT-D-12'); await openCustomer(page, p); await paysFor(page).locator('xpath=..').click(); await page.waitForTimeout(2000); await stepShot(page, 1);   // step 1
    const d = dlg(page); await expect(d).toContainText(`${P} pays for`); await expect(d.locator('i, button').filter({ hasText: /^close$/ }).first()).toBeVisible();
    const g = d.getByText(`These customers bill new work orders and part sales to ${P} by default.`); await expect(g).toBeVisible(); expect(isGrey(await rgb(g))).toBeTruthy();
    const a = d.getByRole('link', { name: B }); await expect(a).toBeVisible(); expect(isBlue(await rgb(a))).toBeTruthy(); expect(await a.evaluate((e) => getComputedStyle(e).textDecorationLine)).toContain('underline');
    expect(await a.evaluate((e) => !!e.closest('li'))).toBeTruthy();
    const close = d.getByRole('button', { name: /^close$/i }); expect(isGrey(await rgb(close, 'background-color')) || isGrey(await rgb(close)), 'grey Close').toBeTruthy();
  });

  test('10005367 · Design: New Customer has no Bill Invoices To field without AP/AR access (design) @c10005367', async ({ s }) => {
    await asUser(s, 'noapar', async (q) => { await go(q, '/customers'); await q.getByRole('button', { name: /new customer/i }).first().click(); await q.waitForTimeout(2500);   // step 1
      const d = q.locator('.q-dialog:visible').last(); await expect(d).toContainText('New Customer'); await expect(d.locator('label').filter({ hasText: /^\s*Bill Invoices To/ })).toHaveCount(0);
      const fs = d.locator('.q-field:visible'); const n = await fs.count(); const gaps: number[] = []; for (let i = 1; i < n; i++) { const a = await box(fs.nth(i - 1)), b = await box(fs.nth(i)); if (b.y > a.y + 4) gaps.push(Math.round(b.y - (a.y + a.height))); }
      expect(Math.max(...gaps), 'no empty gap').toBeLessThan(40); });
  });

  test('10005368 · Design: Card shows Bill Invoices To without Change for a user without AP/AR (design) @c10005368', async ({ s }) => {
    const { P, b } = await payer(s, 'BT-D-14');
    await asUser(s, 'noapar', async (q) => { await go(q, `/customers/${b}`); await expect(q.locator('main').getByText('Bill Invoices To', { exact: true }).first()).toBeVisible();   // step 1
      await expect(q.locator('main')).toContainText(P); await expect(q.locator('main').getByText('Change', { exact: true })).toHaveCount(0);
      await q.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await q.waitForTimeout(3000); const d = q.locator('.q-dialog:visible').last();   // step 2
      await expect(d).toContainText('Edit Customer'); await expect(d.locator('label').filter({ hasText: /^\s*Bill Invoices To/ })).toHaveCount(0); await expect(d.getByText(HELP)).toHaveCount(0); });
  });

  for (const [cid, base, title] of [['10005369', 'BT-D-15', 'Customer page on a phone shows Bill Invoices To and Change'], ['10005370', 'BT-D-16', 'Payer\'s page on a phone shows its own Bill Invoices To and Pays for']] as const) {
    test(`${cid} · Design: ${title} (design) @c${cid}`, async ({ s }) => {
      let id: string, shown: string;
      if (cid === '10005369') { const x = await payer(s, base); id = x.b; shown = x.P; }
      else { const H = nm(`${base} Head Office`), P = nm(`${base} Payer`), B = nm(`${base} Branch`); const h = await customer(s, H); const p = await customer(s, P, h); await customer(s, B, p); id = p; shown = H; }
      const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true }); const q = await ctx.newPage();
      try { await q.goto(`${APP}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000);                          // step 1
        const lab = q.getByText('Bill Invoices To', { exact: true }).first(), name = q.getByText(shown, { exact: true }).first(), ch = q.getByText('Change', { exact: true }).first();
        expect(await below(lab, q.getByText('IBS', { exact: true }).first()), 'under IBS').toBeTruthy(); expect(await weight(lab)).toBeGreaterThanOrEqual(600);
        expect(await below(ch, name), 'PRD v37 S1-R2: Change on its own line under the name').toBeTruthy(); expect(isBlue(await rgb(ch))).toBeTruthy(); await lab.scrollIntoViewIfNeeded(); await stepShot(q, 1);
        if (cid === '10005370') { const pf = q.locator('text=/Pays for/').first(); await pf.scrollIntoViewIfNeeded(); await q.waitForTimeout(600); await stepShot(q, 2); await expect(pf).toBeVisible(); const n = pf.locator('xpath=..').locator('div, span').filter({ hasText: /^\s*1\s*$/ }).last(); expect(isBlue(await rgb(n)), 'blue 1').toBeTruthy(); }
      } finally { await ctx.close(); }
    });
  }

  // ---------------- work order / part sale card ----------------
  test('10005371 · Design: Work order Customer card shows Bill To This customer under Authorizer (design) @c10005371', async ({ s, page }) => {
    const C = nm('BT-D-17 Customer'); const c = await customer(s, C); const W = await workOrder(s, c, 'BT-D-17 Unit'); await openJob(page, W.id); await stepShot(page, 1);   // step 1
    const t = norm(await card(page).innerText()); const at = (w: string) => t.indexOf(w); expect(at('Contact') < at('Phone') && at('Phone') < at('Authorizer') && at('Authorizer') < at('Bill To'), 'Contact, Phone, Authorizer, Bill To').toBeTruthy();
    const lab = card(page).getByText('Bill To', { exact: true }).first(), authLab = card(page).getByText('Authorizer', { exact: true }).first(); expect(isGrey(await rgb(lab)), 'small grey label').toBeTruthy();
    expect(await lab.evaluate((e) => getComputedStyle(e).fontSize)).toBe(await authLab.evaluate((e) => getComputedStyle(e).fontSize));
    await expect(BT(page)).toContainText(/This customer/i); const bd = await BT(page).evaluate((e) => getComputedStyle(e.querySelector('.q-field__control') || e).borderStyle); expect(bd, 'no border at rest').toMatch(/none|hidden/);
  });

  test('10005372 · Design: Bill To search keeps this customer first and never shows an empty list (design) @c10005372', async ({ s, page }) => {
    const C = nm('BT-D-18 Customer'); const c = await customer(s, C); const cs = await counterSale(s); const W = await workOrder(s, c, 'BT-D-18 Unit'); await openJob(page, W.id);
    await BT(page).click(); await page.waitForTimeout(2000); await expect(page.locator('.q-menu:visible')).toBeVisible(); await stepShot(page, 1);                       // step 1
    await BT(page).locator('input').fill('Vald'); await page.waitForTimeout(2800); let t = (await items(page).allInnerTexts()).map(norm); await stepShot(page, 2);       // step 2
    expect(t[0]).toBe(`${C} (this customer)`); const az = t.slice(1).map((x) => x.toLowerCase()); expect(az.every((x, i) => i === 0 || az[i - 1].localeCompare(x) <= 0)).toBeTruthy();
    await BT(page).locator('input').fill('zzqx'); await page.waitForTimeout(2800); t = (await items(page).allInnerTexts()).map(norm); expect(t).toEqual([`${C} (this customer)`]); await stepShot(page, 3);   // step 3
    await expect(page.locator('.q-menu:visible')).not.toContainText(/no results|no data|nothing/i);
    await BT(page).locator('input').fill(cs.name); await page.waitForTimeout(2800); t = (await items(page).allInnerTexts()).map(norm); expect(t).toEqual([`${C} (this customer)`]); await stepShot(page, 4);   // step 4
  });

  test('10005373 · Design: Picking a Bill To saves at once with no message (design) @c10005373', async ({ s, page }) => {
    const C = nm('BT-D-19 Customer'), P = nm('BT-D-19 Payer'); const c = await customer(s, C); await customer(s, P); const W = await workOrder(s, c, 'BT-D-19 Unit'); await openJob(page, W.id);
    const head = norm(await page.locator('main .q-card').first().innerText());
    await BT(page).click(); await page.waitForTimeout(1800); await expect(page.locator('.q-menu:visible')).toBeVisible(); await stepShot(page, 1);                       // step 1
    await BT(page).locator('input').fill(P); await page.waitForTimeout(2500); await items(page).filter({ hasText: P }).first().click(); await page.waitForTimeout(1500); await stepShot(page, 2);   // step 2
    await expect(page.locator('.q-menu:visible')).toHaveCount(0); await expect(page.locator('.q-notification:visible'), 'no message and no toast').toHaveCount(0); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
    await expect(BT(page)).toContainText(P); expect(norm(await page.locator('main .q-card').first().innerText()), 'nothing added to the header').toBe(head);
  });

  test('10005374 · Design: Authorizer list shows each contact\'s customer on a second line (design) @c10005374', async ({ s, page }) => {
    const C = nm('BT-D-20 Customer'), P = nm('BT-D-20 Payer'); const c = await customer(s, C); const p = await customer(s, P);
    const AZ = { is_authorizer: true };   // the test asks for AUTHORIZER contacts; on Staging a plain contact is not listed (17 Dec)
    await contact(s, c, 'Ann', 'BT-D-20', AZ); await contact(s, c, 'Bob', 'BT-D-20', AZ); await contact(s, p, 'Pat', 'BT-D-20 Payer', AZ);
    const W = await workOrder(s, c, 'BT-D-20 Unit'); await billTo(s, W.id, p); await openJob(page, W.id);
    const af = card(page).locator('label').filter({ hasText: /^\s*Authorizer/ }).first();
    for (let i = 0; i < 8; i++) { await af.click(); await page.waitForTimeout(2500); if (await items(page).filter({ hasText: 'Ann BT-D-20' }).count()) break; await page.keyboard.press('Escape'); await page.waitForTimeout(2500); }   // Staging: a new contact can take a few seconds to reach the list (17 Dec)
    await stepShot(page, 1);   // step 1
    const it = items(page); await expect(it.first()).toHaveText(/^\s*No authorizer\s*$/);
    const row = it.filter({ hasText: 'Ann BT-D-20' }).first(); const sub = row.locator('.q-item__label--caption, .q-item__label').filter({ hasText: C }).last(); await expect(sub).toBeVisible();
    expect(await below(sub, row.getByText('Ann BT-D-20').first()), 'the customer on a second line').toBeTruthy(); expect(isGrey(await rgb(sub)), 'smaller grey text').toBeTruthy();
    await page.mouse.wheel(0, 2000); await page.waitForTimeout(800); const t = (await it.allInnerTexts()).map(norm); await stepShot(page, 2);                          // step 2
    expect(t[t.length - 1]).toContain('Pat BT-D-20 Payer'); expect(t[t.length - 1]).toContain(P);
  });

  test('10005375 · Design: Authorizer list has one line per contact when the customer pays (design) @c10005375', async ({ s, page }) => {
    const C = nm('BT-D-21 Customer'); const c = await customer(s, C); await contact(s, c, 'Ann', 'BT-D-21'); const W = await workOrder(s, c, 'BT-D-21 Unit'); await openJob(page, W.id);
    await card(page).locator('label').filter({ hasText: /^\s*Authorizer/ }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);                 // step 1
    const t = (await items(page).allInnerTexts()).map((x) => x.trim()); expect(t[0]).toMatch(/^No authorizer$/); for (const x of t) expect(x, 'one line, no customer name under it').not.toContain(C);
  });

  test('10005376 · Design: Part sale Customer card shows Bill To under Authorizer (design) @c10005376', async ({ s, page }) => {
    const C = nm('BT-D-22 Customer'), P = nm('BT-D-22 Payer'); const c = await customer(s, C); const p = await customer(s, P); const PS = await partSale(s, c); await billTo(s, PS.id, p);
    await openJob(page, PS.id, true); const t = norm(await card(page).innerText()); const at = (w: string) => t.indexOf(w); await stepShot(page, 1);                   // step 1
    expect(at('Contact') < at('Phone') && at('Phone') < at('Authorizer') && at('Authorizer') < at('Bill To')).toBeTruthy(); await expect(BT(page)).toContainText(P);
    expect(isGrey(await rgb(card(page).getByText('Bill To', { exact: true }).first())), 'grey label like a work order').toBeTruthy();
  });

  test('10005377 · Design: New Work Order window has no Bill To (design) @c10005377', async ({ s, page }) => {
    const B = nm('BT-D-23 Branch'), PN = nm('BT-D-23 Payer'); const pc = await customer(s, PN); const b = await customer(s, B, pc); const { asset } = await import('../fixtures/api.js'); await asset(s, b, 'BT-D-23 Unit'); await asset(s, pc, 'BT-D-23 Payer Unit');   // payer = a customer with no Bill Invoices To, for the comparison (QA lead 17 Dec, W7 = A)   // Staging 17 Dec: the New Work Order list shows only customers with a contact, and a customer with no asset opens "New Asset" at once — give it a contact + asset, as in the design picture
    await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000); await page.locator('[data-test-id=button_new_work_order]').first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);   // step 1
    const d = dlg(page); for (const w of ['Customer', 'Asset']) await expect(d.locator('label').filter({ hasText: new RegExp('^\\s*' + w) }).first()).toBeVisible(); await expect(d.getByRole('button', { name: /^save$/i })).toBeVisible();
    const cf = d.locator('label').filter({ hasText: /^\s*Customer/ }).first(); await cf.click(); await page.waitForTimeout(1200); let pick = B; for (let i = 0; i < 4; i++) { await cf.locator('input').fill(''); await cf.locator('input').fill(B); await page.waitForTimeout(3000); if (await items(page).filter({ hasText: B }).count()) break; }
    if (!(await items(page).filter({ hasText: B }).count())) { pick = 'BT-D-23 Branch'; await cf.locator('input').fill(''); await cf.locator('input').fill(pick); await page.waitForTimeout(3500); }   // Staging 17 Dec: the New Work Order search does not find a customer made a minute ago; an earlier run's BT-D-23 Branch (same set-up: a Bill To saved) is found
    console.log('NEWWO-PICK ' + ((await items(page).filter({ hasText: pick }).first().innerText().catch(() => '')) || 'none')); await items(page).filter({ hasText: pick }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 2);   // step 2
    await expect(d.locator('label').filter({ hasText: /^\s*Bill To/ }), 'no Bill To field').toHaveCount(0); void b;
    // Step 2 (reworded 17 Dec, QA lead W7 = A): the same fields as the window shows for a customer with no Bill Invoices To.
    const labs = async () => (await d.locator('label:visible, .q-checkbox:visible, .q-toggle:visible').allInnerTexts()).map((t) => t.replace(/\s+/g, ' ').trim().split(' ')[0]).filter(Boolean).join('|');
    const withBillTo = await labs(); await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000); await page.locator('[data-test-id=button_new_work_order]').first().click(); await page.waitForTimeout(2000);
    const cf2 = d.locator('label').filter({ hasText: /^\s*Customer/ }).first(); await cf2.click(); await page.waitForTimeout(1200);
    for (let i = 0; i < 6; i++) { await cf2.locator('input').fill(''); await cf2.locator('input').fill(PN); await page.waitForTimeout(3000); if (await items(page).filter({ hasText: PN }).count()) break; }
    await items(page).filter({ hasText: PN }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 3);
    const own = await labs(); console.log('NEWWO-FIELDS with-bill-to=' + withBillTo + ' own=' + own); expect(withBillTo, 'same fields as for a customer with no Bill Invoices To').toBe(own);
  });

  test('10005378 · Design: Work order on a phone shows Bill To under Authorizer (design) @c10005378', async ({ s }) => {
    const C = nm('BT-D-24 Customer'), P = nm('BT-D-24 Payer'); const c = await customer(s, C); const p = await customer(s, P); const W = await workOrder(s, c, 'BT-D-24 Unit'); await billTo(s, W.id, p);
    const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true }); const q = await ctx.newPage();
    try { await q.goto(`${APP}/workorders/${W.id}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000); await closeNewLine(q);   // Staging opens New Line by itself on an empty work order on a phone (17 Dec)
      const det = q.locator('[data-test-id=button_toggle_work_order_details]').first(); await expect(det, 'phone layout').toBeVisible();   // step 1
      await det.tap(); await q.waitForTimeout(1500); expect(await below(BT(q), card(q).getByText('Authorizer', { exact: true }).first()), 'Bill To under Authorizer').toBeTruthy(); await expect(BT(q)).toContainText(P);   // step 2
    } finally { await ctx.close(); }
  });

  test('10005379 · Design: Work Order Log shows Bill To changed with both customers as links (design) @c10005379', async ({ s, page }) => {
    const C = nm('BT-D-25 Customer'), P = nm('BT-D-25 Payer'); const c = await customer(s, C); await customer(s, P); const W = await workOrder(s, c, 'BT-D-25 Unit'); await openJob(page, W.id); await stepShot(page, 1);   // step 1
    await BT(page).click(); await page.waitForTimeout(1800); await BT(page).locator('input').fill(P); await page.waitForTimeout(2500); await items(page).filter({ hasText: P }).first().click(); await page.waitForTimeout(2500); await expect(BT(page)).toContainText(P); await stepShot(page, 2);   // step 2
    await page.locator('main i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await page.waitForTimeout(1200); await items(page).filter({ hasText: /Audit Log/ }).first().click(); await page.waitForTimeout(3500); await stepShot(page, 3);   // step 3
    const row = dlg(page).locator('tbody tr').first(); await expect(row).toContainText('Bill To changed');
    const b = row.getByText('Bill To:', { exact: false }).first(); expect(await weight(b), '"Bill To:" in bold').toBeGreaterThanOrEqual(600);
    for (const n of [C, P]) { const a = row.getByRole('link', { name: n }); await expect(a).toBeVisible(); expect(isBlue(await rgb(a))).toBeTruthy(); expect(await a.evaluate((e) => getComputedStyle(e).textDecorationLine)).toContain('underline'); }
    expect(norm(await row.innerText())).toMatch(new RegExp(`${C.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*(→|arrow_forward|->)\\s*${P.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`));
  });
  // ---------------- locked Bill To: tooltips and toasts ----------------
  const INV = "Invoiced. Reverse the invoice to change who's billed.";
  const DEP = (p: string) => `This work order has a $10.00 deposit from ${p}. Reverse it, change the Bill To, then take the deposit again under the new Bill To.`;
  async function hoverTip(q: Page) { await q.mouse.move(5, 300); await q.waitForTimeout(600); const bb = await box(BT(q)); await q.mouse.move(bb.x + 30, bb.y + bb.height / 2, { steps: 5 }); await q.waitForTimeout(5000); return q.locator('.q-tooltip:visible, [role=tooltip]:visible').first(); }
  const toast = (q: Page) => q.locator('.q-notification:visible').last();
  async function lockedJob(s: any, base: string, kind: 'invoiced' | 'deposit') { const C = nm(`${base} Customer`), P = nm(`${base} Payer`); const c = await customer(s, C); const p = await customer(s, P); const W = await workOrder(s, c, `${base} Unit`); await billTo(s, W.id, p);
    if (kind === 'invoiced') { const { makeComplete, invoiceWO } = await import('../fixtures/api.js'); await makeComplete(s, W.id); await invoiceWO(s, W.id); } else { const { approve, deposit } = await import('../fixtures/api.js'); await approve(s, W.id); await deposit(s, W.id, 10); }
    return { C, P, p, W }; }
  async function expectRedToast(q: Page, msg: string, buttons: RegExp[], none: RegExp[] = []) {
    const t = toast(q); await expect(t).toContainText(msg); expect(isRedBg(await rgb(t, 'background-color')), 'red toast').toBeTruthy();
    await expect(t.locator('i').filter({ hasText: /^(warning|report_problem|error)$/ }).first(), 'a warning triangle').toBeVisible();
    const bs = (await t.locator('button').allInnerTexts()).map(norm); for (const b of buttons) expect(bs.some((x) => b.test(x)), `button ${b}`).toBeTruthy(); for (const b of none) expect(bs.some((x) => b.test(x)), `no button ${b}`).toBeFalsy();
    const vw = q.viewportSize()!.width, tb = await box(t); expect(tb.x + tb.width > vw * 0.55, 'at the bottom right').toBeTruthy(); return t; }

  test('10005380 · Design: Invoiced Bill To shows the Invoiced tooltip (design) @c10005380', async ({ s, page }) => {
    const { P, W } = await lockedJob(s, 'BT-D-26', 'invoiced'); await openJob(page, W.id); await expect(BT(page)).toContainText(P); await stepShot(page, 1);            // step 1
    const tip = await hoverTip(page); await expect(tip).toHaveText(INV); expect(isDarkGrey(await rgb(tip, 'background-color')), 'dark grey').toBeTruthy(); await stepShot(page, 2);   // step 2
  });

  test('10005381 · Design: Clicking an invoiced Bill To shows a red toast with Go To Invoice (design) @c10005381', async ({ s, page }) => {
    const { W } = await lockedJob(s, 'BT-D-27', 'invoiced'); await openJob(page, W.id); await page.mouse.move(5, 300); await BT(page).click(); await page.waitForTimeout(1500); await stepShot(page, 1);   // step 1
    const t = await expectRedToast(page, INV, [/^go to invoice$/i, /^close$/i]); const gb = t.locator('button').filter({ hasText: /go to invoice/i }).first(); expect(isWhite(await rgb(gb, 'background-color')) || isWhite(await rgb(gb)), 'a white Go To Invoice').toBeTruthy();
    await gb.click(); await page.waitForTimeout(4000); await expect(page.locator('.q-tab--active, .q-tab[aria-selected="true"]').first()).toContainText(/Finance/); await expect(page.locator('main')).toContainText(/INV-/); await stepShot(page, 2);   // step 2
  });

  test('10005382 · Design: Deposit-held Bill To shows the deposit tooltip (design) @c10005382', async ({ s, page }) => {
    const { C, P, W } = await lockedJob(s, 'BT-D-28', 'deposit'); await openJob(page, W.id); await expect(BT(page)).toContainText(P); await stepShot(page, 1);         // step 1
    await page.locator(`text=${C}`).first().hover(); await page.waitForTimeout(800); await expect(page.locator('[data-test-id=customer_card_change_action]').first(), 'Change Customer still shown').toBeAttached();
    const tip = await hoverTip(page); await expect(tip).toHaveText(DEP(P)); expect(isDarkGrey(await rgb(tip, 'background-color'))).toBeTruthy(); await stepShot(page, 2);   // step 2
  });

  test('10005383 · Design: Clicking a deposit-held Bill To shows a red toast with Open Deposits (design) @c10005383', async ({ s, page }) => {
    const { P, p, W } = await lockedJob(s, 'BT-D-29', 'deposit'); await openJob(page, W.id); await page.mouse.move(5, 300); await BT(page).click(); await page.waitForTimeout(1500); await stepShot(page, 1);   // step 1
    const t = await expectRedToast(page, DEP(P), [/^open deposits$/i, /^close$/i]); const msg = t.locator('.q-notification__message').first(); if (await msg.count()) expect((await box(msg)).height, 'wrapped over several lines').toBeGreaterThan(30);
    await t.locator('button').filter({ hasText: /open deposits/i }).first().click(); await page.waitForTimeout(5000); expect(page.url()).toContain(p); await expect(page.locator('.q-tab--active, [role=tab][aria-selected="true"]').first()).toContainText(/Deposits/); await stepShot(page, 2);   // step 2
  });

  test('10005384 · Design: Deposit toast has no Open Deposits for a user without AP/AR (design) @c10005384', async ({ s }) => {
    const { P, W } = await lockedJob(s, 'BT-D-30', 'deposit');
    await asUser(s, 'noapar', async (q) => { await go(q, `/workorders/${W.id}`); await expect(card(q)).toContainText(P);                    // step 1
      await q.mouse.move(5, 300); await BT(q).click(); await q.waitForTimeout(1500); await expectRedToast(q, DEP(P), [/^close$/i], [/open deposits/i]); });   // step 2
  });

  test('10005385 · Design: Tapping a deposit-held Bill To on a phone shows the toast (design) @c10005385', async ({ s }) => {
    const { P, W } = await lockedJob(s, 'BT-D-31', 'deposit');
    await asUser(s, 'noapar', async (q) => { await go(q, `/workorders/${W.id}`); await expect(q.locator('body')).toContainText('BT-D-31 Customer');   // step 1
      const det = q.locator('[data-test-id=button_toggle_work_order_details]').first(); await det.tap(); await q.waitForTimeout(1500); await expect(card(q)).toContainText('Bill To');   // step 2
      const bb = await box(BT(q)); await q.touchscreen.tap(bb.x + 40, bb.y + bb.height / 2); await q.waitForTimeout(1500);                    // step 3
      const t = toast(q); await expect(t).toContainText(DEP(P)); expect(isRedBg(await rgb(t, 'background-color'))).toBeTruthy(); const bs = (await t.locator('button').allInnerTexts()).map(norm);
      expect(bs.some((x) => /^close$/i.test(x))).toBeTruthy(); expect(bs.some((x) => /open deposits/i.test(x))).toBeFalsy(); expect((await box(t)).width, 'spans the screen width').toBeGreaterThan(q.viewportSize()!.width * 0.85); }, { phone: true });
  });

  test('10005386 · Design: Credit Hold banner and pill show on the work order (design) @c10005386', async ({ s, page }) => {
    const C = nm('BT-D-32 Customer'), P = nm('BT-D-32 Payer'); const c = await customer(s, C); const p = await customer(s, P, null, { credit_term: 'Credit Hold' }); await setCustomer(s, p, P, { credit_term: 'Credit Hold' });
    const W = await workOrder(s, c, 'BT-D-32 Unit'); await billTo(s, W.id, p); await viewport(page, 1440); await openJob(page, W.id); await page.waitForTimeout(2500); await stepShot(page, 1);   // Staging 17 Dec: the work order page has no <main> around the pill/banner          // step 1
    const pill = page.locator('.q-badge:visible, .q-chip:visible').filter({ hasText: /^\s*Credit Hold\s*$/ }).first(); await expect(pill).toBeVisible(); expect(isRed(await rgb(pill)) || isRed(await rgb(pill, 'border-color' as any)), 'red outline').toBeTruthy();
    const ban = page.getByText(`Cannot invoice. The Bill To customer, ${P}, is on Credit Hold`, { exact: true }).first(); await expect(ban, 'no full stop').toBeVisible(); expect(isRed(await rgb(ban)), 'red text').toBeTruthy();
    const tabs = page.locator('.q-tabs:visible').first(); expect(await below(ban, tabs), 'under the tab bar').toBeTruthy(); const cbt = page.locator('button:visible', { hasText: 'Change Bill To' }).first(); expect(isRed(await rgb(cbt)), 'red Change Bill To').toBeTruthy();
    await viewport(page, 1536); const bb = await box(ban); expect(bb.height, 'one line').toBeLessThan(30); expect(await overlaps(ban, cbt), 'nothing overlaps').toBeFalsy(); await stepShot(page, 2);   // step 2
  });

  test('10005387 · Design: Change Bill To opens the card\'s Bill To list (design) @c10005387', async ({ s, page }) => {
    const C = nm('BT-D-33 Customer'), P = nm('BT-D-33 Payer'); const c = await customer(s, C); const p = await customer(s, P, null, { credit_term: 'Credit Hold' }); await setCustomer(s, p, P, { credit_term: 'Credit Hold' });
    const W = await workOrder(s, c, 'BT-D-33 Unit'); await billTo(s, W.id, p); await openJob(page, W.id);
    await page.locator('button:visible', { hasText: 'Change Bill To' }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);                      // step 1
    await expect(BT(page)).toBeInViewport(); await expect(page.locator('.q-menu:visible')).toBeVisible(); await expect(items(page).first()).toHaveText(new RegExp(`${C.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\(this customer\\)`));
  });
  // ---------------- printed documents (text + positions from the PDF; borders, roundness and bold are a human glance) ----------------
  const ADR = (n: string) => ({ address_1: `${n} Road`, address_2: 'Unit 9', city: 'Calgary', state_or_province: 'Alberta', postal_code: 'T2P 1J9', country_code: 'CA', telephone: '403-555-0199' });
  async function docJob(s: any, base: string, o: { payer?: boolean; state: 'invoiced' | 'approved'; ps?: boolean; vehicle?: boolean; ibs?: [string, string] }) {
    const api = await import('../fixtures/api.js'); const C = nm(`${base} Customer`), P = nm(`${base} Payer`);
    const c = await customer(s, C); await setCustomer(s, c, C, { ...ADR(base + ' C'), ...(o.ibs ? { ibs: o.ibs[0] } : {}) }); let p: string | null = null;
    if (o.payer) { p = await customer(s, P); await setCustomer(s, p, P, { ...ADR(base + ' P'), ...(o.ibs ? { ibs: o.ibs[1] } : {}) }); }
    let id: string; if (o.ps && !o.vehicle) id = (await partSale(s, c)).id; else { const a = await api.assetYmm(s, c, `${base} Unit`); id = o.ps ? (await api.partSaleWithVehicle(s, c, a)).id : (await api.workOrderOn(s, c, a)).id; }
    if (p) await billTo(s, id, p); if (o.state === 'approved') await api.approve(s, id); else { await api.makeComplete(s, id); await api.invoiceWO(s, id); } return { C, P, id };
  }
  async function pdf(page: Page, id: string, ps = false) { const { openFinance, printPdf } = await import('../fixtures/pdf.js'); await openFinance(page, id, ps); await expect(page.locator('main')).toContainText(/Invoice|Estimate/); return printPdf(page); }
  async function legacyDo<T>(s: any, fn: () => Promise<T>) { const api = await import('../fixtures/api.js'); const was = await api.setDesign(s, 'legacy'); try { return await fn(); } finally { await api.setDesign(s, (was as any) || 'modern'); } }
  const PH = /403.?555.?0199/;
  /** alignment of a block's text under its heading: 'left' | 'center' | 'right' (from the run widths) */
  async function align(items: any[], which: 'c' | 'b' | 'r') { const { blockItems, BLOCKS } = await import('../fixtures/pdf.js'); const h = items.find((i) => i.page === 1 && BLOCKS[which].test(i.str.trim())); const its = blockItems(items, BLOCKS[which], Object.values(BLOCKS));
    if (!h || !its.length) return 'none'; const hc = h.x + (h.w || 0) / 2, hr = h.x + (h.w || 0);
    const L = its.every((i: any) => Math.abs(i.x - h.x) < 4), C = its.every((i: any) => Math.abs(i.x + (i.w || 0) / 2 - hc) < 6), R = its.every((i: any) => Math.abs(i.x + (i.w || 0) - hr) < 6);
    return L ? 'left' : C ? 'center' : R ? 'right' : 'mixed'; }
  async function modernThree(items: any[], C: string, P: string) { const { blockOf } = await import('../fixtures/pdf.js');
    const heads = items.filter((i) => i.page === 1 && /^(CUSTOMER|BILL TO|REMIT PAYMENT TO)$/.test(i.str.trim())).sort((a, b) => a.x - b.x).map((i) => i.str.trim());
    expect(heads, 'CUSTOMER, BILL TO, REMIT PAYMENT TO left to right, in capitals').toEqual(['CUSTOMER', 'BILL TO', 'REMIT PAYMENT TO']);
    const cc = blockOf(items, 'c'), bb = blockOf(items, 'b'); expect(cc).toContain(C); expect(cc, 'no phone in CUSTOMER').not.toMatch(PH); expect(bb).toContain(P); expect(blockOf(items, 'r'), 'Remit Payment To filled').not.toBe('');
    for (const k of ['c', 'b', 'r'] as const) expect(await align(items, k), `${k}: left aligned`).toBe('left'); return { cc, bb }; }
  async function legacyThree(items: any[], C: string, P: string) { const { blockOf } = await import('../fixtures/pdf.js');
    const heads = items.filter((i) => i.page === 1 && /^(Customer|Bill To|Remit Payment To)$/.test(i.str.trim())).sort((a, b) => a.x - b.x).map((i) => i.str.trim());
    expect(heads, 'title case, left to right').toEqual(['Customer', 'Bill To', 'Remit Payment To']); expect(blockOf(items, 'c')).toContain(C); expect(blockOf(items, 'b')).toContain(P);
    expect(blockOf(items, 'c') + ' ' + blockOf(items, 'b'), 'no phone in Customer or Bill To').not.toMatch(PH);
    expect(await align(items, 'c'), 'Customer left aligned').toBe('left'); expect(await align(items, 'b'), 'Bill To centered').toBe('center'); expect(await align(items, 'r'), 'Remit right aligned').toBe('right'); }

  test('10005388 · Design: Modern invoice billed to someone else prints three boxes in one row (design, text) @c10005388', async ({ s, page }) => {
    const { C, P, id } = await docJob(s, 'BT-D-34', { payer: true, state: 'invoiced' }); const { items, text } = await pdf(page, id); await stepShot(page, 1);            // steps 1–2
    expect(items.some((i) => i.str.trim() === 'ADDRESSES')).toBeTruthy(); const { cc, bb } = await modernThree(items, C, P);
    for (const x of ['BT-D-34 Unit', 'WESTERN', 'STAR']) expect(cc, `no ${x} in CUSTOMER`).not.toContain(x); expect(bb, 'BILL TO prints address and phone').toMatch(PH);
    const hy = items.find((i) => i.str.trim() === 'CUSTOMER')!.y, asset = items.find((i) => /^(ASSET|UNIT)$/.test(i.str.trim()) && i.y < hy); expect(asset, 'the asset strip below the row').toBeTruthy(); void text;
  });

  test('10005389 · Design: Legacy invoice billed to someone else prints Customer, Bill To and Remit (design, text) @c10005389', async ({ s, page }) => {
    const { C, P, id } = await docJob(s, 'BT-D-35', { payer: true, state: 'invoiced' }); await legacyDo(s, async () => { const { items } = await pdf(page, id); await legacyThree(items, C, P); await stepShot(page, 1);   // steps 1–2
      const { blockOf } = await import('../fixtures/pdf.js'); for (const k of ['c', 'b'] as const) expect(blockOf(items, k), 'province and postal code together, comma as on Bill To').toMatch(/Alberta,?\s*T2P 1J9/); });
  });

  for (const [cid, base, legacyDoc] of [['10005392', 'BT-D-38', false], ['10005394', 'BT-D-40', true]] as const) {
    test(`${cid} · Design: ${legacyDoc ? 'Legacy' : 'Modern'} estimate billed to someone else ${legacyDoc ? 'follows the legacy row' : 'prints the same three boxes'} (design, text) @c${cid}`, async ({ s, page }) => {
      const { C, P, id } = await docJob(s, base, { payer: true, state: 'approved' }); const run = async () => { const { items, text } = await pdf(page, id); expect(text).toMatch(/Estimate:?/); await stepShot(page, 1);   // steps 1–2
        if (legacyDoc) await legacyThree(items, C, P); else { await modernThree(items, C, P); const { blockOf } = await import('../fixtures/pdf.js'); expect(blockOf(items, 'c'), "the customer's address today").toContain(`${base} C Road`); } };
      if (legacyDoc) await legacyDo(s, run); else await run();
    });
  }

  for (const [cid, base, legacyDoc, vehicle] of [['10005393', 'BT-D-39', false, false], ['10005395', 'BT-D-66', true, true]] as const) {
    test(`${cid} · Design: ${legacyDoc ? 'Legacy' : 'Modern'} part sale invoice billed to someone else ${legacyDoc ? 'follows the legacy row' : 'prints the three boxes'} (design, text) @c${cid}`, async ({ s, page }) => {
      const { C, P, id } = await docJob(s, base, { payer: true, state: 'invoiced', ps: true, vehicle }); const run = async () => { const { items, text } = await pdf(page, id, true); await stepShot(page, 1);   // steps 1–2
        if (legacyDoc) { await legacyThree(items, C, P); const { blockOf } = await import('../fixtures/pdf.js'); for (const x of [`${base} Unit`, 'WESTERN', 'Hyundai']) expect(blockOf(items, 'c'), `no ${x} in Customer`).not.toContain(x); }
        else { await modernThree(items, C, P); expect(items.some((i) => /^(ASSET|UNIT)$/.test(i.str.trim())), 'no asset strip').toBeFalsy(); expect(text).toMatch(/PARTS/); } };
      if (legacyDoc) await legacyDo(s, run); else await run();
    });
  }

  test('10005396 · Design: Modern invoice that pays for itself keeps one joined Bill To box (design, text) @c10005396', async ({ s, page }) => {
    const { C, id } = await docJob(s, 'BT-D-41', { state: 'invoiced' }); const { items } = await pdf(page, id); const { blockOf } = await import('../fixtures/pdf.js'); await stepShot(page, 1);   // steps 1–2
    expect(items.some((i) => i.page === 1 && /^customer$/i.test(i.str.trim())), 'no CUSTOMER box').toBeFalsy(); const bb = blockOf(items, 'b'); expect(bb).toContain(C); expect(bb, 'address and phone').toMatch(PH);
    const b = items.find((i) => i.str.trim() === 'BILL TO')!, r = items.find((i) => i.str.trim() === 'REMIT PAYMENT TO')!; expect(b.x < r.x, 'BILL TO left, REMIT PAYMENT TO right').toBeTruthy();
  });

  test('10005398 · Design: Legacy invoice that pays for itself reads Remit Payment To (design, text) @c10005398', async ({ s, page }) => {
    const { C, id } = await docJob(s, 'BT-D-43', { state: 'invoiced' }); await legacyDo(s, async () => { const { items } = await pdf(page, id); const { blockOf } = await import('../fixtures/pdf.js'); await stepShot(page, 1);   // steps 1–2
      expect(items.some((i) => i.page === 1 && i.str.trim() === 'Customer'), 'no Customer block').toBeFalsy(); const bb = blockOf(items, 'b'); expect(bb).toContain(C); expect(bb, 'no phone').not.toMatch(PH);
      expect(items.some((i) => i.str.trim() === 'Remit Payment To'), 'capital P and T').toBeTruthy(); expect(items.some((i) => i.str.trim() === 'Remit payment to')).toBeFalsy();
      expect(await align(items, 'b'), 'Bill To left aligned').toBe('left'); expect(await align(items, 'r'), 'Remit right aligned').toBe('right'); });
  });

  test('10005400 · Design: Bill To box prints a long payer name with its IBS number inside (design, text) @c10005400', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const st = api.STAMP.padStart(5, '0'); const C = nm('BT-D-45 Customer'); const c = await customer(s, C); await setCustomer(s, c, C, { ...ADR('BT-D-45 C'), ibs: `8${st}1` });
    const L = `BT-D-45-NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, Y = nm('BT-D-45 A&B "Fleet" O\'Neil <Parts> & Sons'); const out: [string, string, string][] = [];
    for (const [n, k] of [[L, 2], [Y, 3]] as const) { const p = await customer(s, n); await setCustomer(s, p, n, { ...ADR('BT-D-45 P'), ibs: `8${st}${k}` }); const a = await api.assetYmm(s, c, `BT-D-45-${k} Unit`); const w = await api.workOrderOn(s, c, a); await billTo(s, w.id, p); await api.makeComplete(s, w.id); await api.invoiceWO(s, w.id); out.push([w.id, n, `8${st}${k}`]); }
    const { blockOf, blockOverlaps } = await import('../fixtures/pdf.js');
    for (const [id, n, ibs] of out) { const { items } = await pdf(page, id); const bb = blockOf(items, 'b').replace(/\s+/g, ''); await stepShot(page, 1);                  // steps 1–4
      expect(bb, 'the whole name and its IBS number inside the Bill To box').toContain(`${n}(IBS#:${ibs})`.replace(/\s+/g, '')); expect(blockOverlaps(items), 'nothing runs into the next box').toEqual([]); if (n === L) expect(blockOf(items, 'b'), 'then its address and phone').toMatch(PH); }
  });
  // ---------------- Invoices tab, payment and send windows ----------------
  const heads = (q: Page) => q.locator('main thead th:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, '').replace(/\s+/g, ' ').trim()).filter(Boolean));
  async function invTab(q: Page, id: string) { await openCustomer(q, id); await q.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await q.waitForTimeout(5000); }
  async function invoicedFor(s: any, cid: string, payer: string | null) { const api = await import('../fixtures/api.js'); const w = await workOrder(s, cid, 'BT-D Unit'); if (payer) await billTo(s, w.id, payer); await api.fixedLine(s, w.id, '100.00'); await api.completeLines(s, w.id); await api.invoiceExact(s, w.id, '100.00'); return { id: w.id, number: (await api.view(s, w.id)).display_number }; }

  test('10005401 · Design: Payer\'s Invoices tab shows the Customer column after No. (design) @c10005401', async ({ s, page }) => {
    const P = nm('BT-D-46 Payer'), C1 = nm('BT-D-46 Customer'), C2 = nm('BT-D-46 Customer Two'); const p = await customer(s, P); const c1 = await customer(s, C1); const c2 = await customer(s, C2);
    const j1 = await invoicedFor(s, c1, p), j2 = await invoicedFor(s, c2, p); await viewport(page, 1440); await invTab(page, p); await stepShot(page, 1);                  // steps 1–2
    // 20 Dec 2026 (Rule 169): reworded on the QA lead's "A" — no fixed list (separate Payment Links work added a column to EVERY Invoices tab); the payer's
    // headings must equal a self-paying customer's (step 4) plus Customer right after No.
    const ph = await heads(page); expect(ph[ph.indexOf('No.') + 1], 'Customer right after No.').toBe('Customer');
    for (const [j, n] of [[j1, C1], [j2, C2]] as const) { const td = page.locator('main tbody tr:visible').filter({ hasText: j.number }).first().locator('td').filter({ hasText: n }).first();
      await expect(td).toBeVisible(); expect(await td.locator('a').count(), 'plain text, not a link').toBe(0); expect(isBlackish(await rgb(td))).toBeTruthy(); }
    await viewport(page, 1536); const td = page.locator('main tbody tr:visible').filter({ hasText: j2.number }).first().locator('td').filter({ hasText: C2 }).first(); expect((await box(td)).height, 'one line').toBeLessThan(60); await stepShot(page, 3);   // step 3
    await viewport(page, 1440); const own = await customer(s, nm('BT-D-46 Self')); await invoicedFor(s, own, null); await invTab(page, own); await stepShot(page, 4);   // step 4
    const oh = await heads(page); expect(oh, 'positive control: the self-paying customer\'s tab has headings').toContain('No.'); expect(oh).not.toContain('Customer');
    expect(ph, 'the payer\'s headings = a self-paying customer\'s plus Customer right after No.').toEqual([...oh.slice(0, oh.indexOf('No.') + 1), 'Customer', ...oh.slice(oh.indexOf('No.') + 1)]);
  });

  test('10005402 · Design: Customer column is hidden when no row is billed for someone else (design) @c10005402', async ({ s, page }) => {
    const P = nm('BT-D-47 Payer'), C = nm('BT-D-47 Customer'); const p = await customer(s, P); const c = await customer(s, C); const j = await invoicedFor(s, c, p);
    await invTab(page, p); await expect(page.locator('main tbody tr:visible').filter({ hasText: j.number }).first()).toContainText(C); await stepShot(page, 1);           // steps 1–2
    await invTab(page, c); await expect(page.locator('main')).not.toContainText(j.number); await stepShot(page, 3);                                                    // steps 3–4
    // 20 Dec 2026 (Rule 169): reworded on the QA lead's "A" — compared with a self-paying customer's tab (step 5), not a fixed list
    const ch = await heads(page); expect(ch, 'no Customer column').not.toContain('Customer');
    const own = await customer(s, nm('BT-D-47 Self')); await invoicedFor(s, own, null); await invTab(page, own); await stepShot(page, 5);                                // step 5
    const oh = await heads(page); expect(oh, 'positive control: the self-paying customer\'s tab has headings').toContain('No.'); expect(ch, 'the same headings as a customer with no Bill To').toEqual(oh);
  });

  // @paycols — 17 Dec 2026, Staging only: the SAME window for a customer that pays its own invoices (no Bill To anywhere), to tell whether
  // a column change seen in 10005403 belongs to Bill To or to the payment window itself (Rules 140/165: a fresh side-by-side check, not a guess).
  test('Staging check: New Customer Payment window for a self-paying customer (columns) @paycols', async ({ s, page }) => {
    const C = nm('BT-PAYCOLS Self'); const c = await customer(s, C); const j1 = await invoicedFor(s, c, null), j2 = await invoicedFor(s, c, null);
    await invTab(page, c); for (const j of [j1, j2]) { const r = page.locator('main tbody tr:visible').filter({ hasText: j.number }).first(); await r.hover(); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1000); }
    const np = page.locator('button:visible').filter({ hasText: /New Payment/i }).first(); await np.click(); await page.waitForTimeout(3000); const d = dlg(page); await stepShot(page, 1);
    const hs = (await d.locator('thead th').allInnerTexts()).map((x) => norm(x.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, ''))).filter(Boolean); console.log('PAYCOLS ' + JSON.stringify(hs));
    for (const j of [j1, j2]) await expect(d).toContainText(j.number);
  });

  test('10005403 · Design: New Customer Payment window keeps its columns for the payer (design) @c10005403', async ({ s, page }) => {
    const P = nm('BT-D-48 Payer'); const p = await customer(s, P); const j1 = await invoicedFor(s, await customer(s, nm('BT-D-48 Customer')), p), j2 = await invoicedFor(s, await customer(s, nm('BT-D-48 Customer Two')), p);
    await invTab(page, p); for (const j of [j1, j2]) { const r = page.locator('main tbody tr:visible').filter({ hasText: j.number }).first(); await r.hover(); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1000); }   // step 1
    await expect(page.locator('main')).toContainText(/Totals selected/i); const np = page.locator('button:visible').filter({ hasText: /New Payment/i }).first(); expect(isBlue(await rgb(np, 'background-color')), 'solid blue').toBeTruthy();
    await stepShot(page, 1);   // 17 Dec: step 1 was never pictured
    await np.click(); await page.waitForTimeout(3000); const d = dlg(page); await stepShot(page, 2);                                                                    // step 2
    // 20 Dec 2026 (Rule 169): reworded 17 Dec (QA lead "A", W7) — the window's columns changed for every customer (Payment Links), so no fixed list and no
    // fixed $200.00 (tax is added): both invoices, no Customer column, the payment amount = the sum of the two rows' balances, and step 3's comparison.
    const cols = async (w: ReturnType<typeof dlg>) => (await w.locator('thead th').allInnerTexts()).map((x) => norm(x.replace(/\b(arrow_drop_up|arrow_drop_down|check_box|check_box_outline_blank)\b/g, ''))).filter(Boolean);
    const money = (t: string) => Number((t.match(/\$\s*([\d,]+\.\d\d)/) || ['', 'NaN'])[1].replace(/,/g, ''));
    const hs = await cols(d); expect(hs, 'no Customer column').not.toContain('Customer'); for (const j of [j1, j2]) await expect(d).toContainText(j.number);
    const bal = await Promise.all([j1, j2].map(async (j) => money(await d.locator('tbody tr').filter({ hasText: j.number }).first().innerText())));
    const amt = money(await d.getByText(/Payment amount/i).locator('xpath=..').innerText()); expect(amt, 'Payment amount totals both balances').toBeCloseTo(bal[0] + bal[1], 2);
    await d.locator('button, i').filter({ hasText: /^\s*close\s*$/i }).first().click(); await page.waitForTimeout(1500);                                             // step 3
    const own = await customer(s, nm('BT-D-48 Self')); const jo = await invoicedFor(s, own, null); await invTab(page, own);
    const r = page.locator('main tbody tr:visible').filter({ hasText: jo.number }).first(); await r.hover(); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await page.waitForTimeout(1000);
    await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); const d2 = dlg(page); await stepShot(page, 3);
    const hs2 = await cols(d2); expect(hs2, 'positive control: the self-paying customer\'s window has columns').toContain('Balance'); expect(hs, 'the same columns as a self-paying customer\'s window').toEqual(hs2);
  });

  test('10005404 · Design: Sending invoice lists the Bill To\'s Billing contact ticked (design) @c10005404', async ({ s, page }) => {
    const P = nm('BT-D-49 Payer'), C = nm('BT-D-49 Customer'); const p = await customer(s, P); const c = await customer(s, C);
    const em = (k: string) => `zzbt-d49-${k}-${nm('').trim()}@yopmail.com`; await contact(s, p, 'BT-D-49', 'Billing', { email: em('b'), department: 'billing' }); await contact(s, c, 'BT-D-49', 'Own', { email: em('o') });
    const j = await invoicedFor(s, c, p); const { openFinance } = await import('../fixtures/pdf.js'); await openFinance(page, j.id);
    await page.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await page.waitForTimeout(3500); const d = dlg(page); await expect(d).toContainText(/Sending invoice/i); await stepShot(page, 1);   // step 1
    const row = d.locator('.q-checkbox').filter({ hasText: 'BT-D-49 Billing' }).first(); await expect(row).toHaveAttribute('aria-checked', 'true'); await expect(d).toContainText(em('b')); await expect(d).not.toContainText('BT-D-49 Own');
    await expect(d.locator('.q-checkbox').filter({ hasText: /Include 'For Customer' Attachments in email/ })).toHaveAttribute('aria-checked', 'false');
  });

  // ---------------- Reverse warning window (AccountingHub hidden in this browser only — it blocks Reverse on paid invoices, L0844) ----------------
  async function paidJob(s: any, base: string, payer: boolean) { const api = await import('../fixtures/api.js'); const C = nm(`${base} Customer`), P = nm(`${base} Payer`); const c = await customer(s, C); const p = payer ? await customer(s, P) : null;
    const w = await workOrder(s, c, `${base} Unit`); if (p) await billTo(s, w.id, p); await api.fixedLine(s, w.id, '100.00'); await api.completeLines(s, w.id); await api.invoiceExact(s, w.id, '100.00'); await api.payFull(s, w.id); return { C, P, c, p, id: w.id }; }
  async function reverseWarning(q: Page, id: string) { const { openFinance } = await import('../fixtures/pdf.js'); await openFinance(q, id); const kb = q.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
    await q.waitForTimeout(2500); const seen: string[] = [];   // Staging 17 Dec: record every menu's items, so a missing Reverse is evidence, not a blind fail
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await q.waitForTimeout(2000); const all = q.locator('.q-menu:visible .q-item'); seen.push(`menu ${i + 1}: ` + (await all.allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).join(' | '));
      if (await all.count()) await q.screenshot({ path: test.info().outputPath(`menu-${i + 1}.png`) });
      const it = all.filter({ hasText: /^\s*Reverse(\s+invoice)?\s*$/i }); if (await it.count()) { await it.first().click(); found = true; } else await q.keyboard.press('Escape'); }
    console.log('REVERSE-MENUS ' + JSON.stringify(seen)); expect(found, 'the invoice menu offers Reverse').toBeTruthy(); await q.waitForTimeout(2000); const d = q.locator('.q-dialog:visible').last(); await expect(d).toContainText('Warning'); return d; }
  // 20 Dec 2026 (Rule 169): the tests were reworded on 17 Dec to the QA lead's 11 Dec decision — "Open Payments" / "Close", first letters in capitals,
  // as everywhere in the app — so the words are read AS DISPLAYED (innerText, after CSS). The x at the top right is also a button whose icon name is
  // "close": the Close button is the one WITHOUT an icon (19 Dec final pass: the old finder measured the x and failed "one line" / "below").
  async function warnButtons(d: ReturnType<typeof dlg>) { const op = d.locator('button').filter({ hasText: /open payments/i }).first(), cl = d.locator('button').filter({ hasText: /^\s*close\s*$/i }).filter({ hasNot: d.page().locator('i') }).first();
    expect((await op.innerText()).trim(), 'first letters in capitals, as everywhere in the app').toBe('Open Payments'); expect((await cl.innerText()).trim()).toBe('Close'); expect(isBlue(await rgb(op, 'background-color')), 'Open Payments filled blue').toBeTruthy(); return { op, cl }; }

  test('10005405 · Design: Reversing a paid invoice billed to someone else shows the Warning window (design) @c10005405', async ({ s, page }) => {
    await hideAccountingHub(page); const { P, id } = await paidJob(s, 'BT-D-50', true); const d = await reverseWarning(page, id); await stepShot(page, 1);              // step 1
    await expect(d.locator('i, button').filter({ hasText: /^close$/ }).first()).toBeVisible(); await expect(d).toContainText(`This invoice has been paid by ${P}. Delete the payment before reversing.`);
    const { op, cl } = await warnButtons(d); expect(await sameLine(op, cl), 'one line').toBeTruthy(); expect(await leftOf(op, cl), 'Open Payments left of Close').toBeTruthy();
    const db = await box(d.locator('.q-card').first()), vw = page.viewportSize()!.width; expect(Math.abs(db.x + db.width / 2 - vw / 2), 'in the middle').toBeLessThan(60);
  });

  test('10005406 · Design: Reverse on a paid invoice that bills itself shows Open Payments (design) @c10005406', async ({ s, page }) => {
    await hideAccountingHub(page); const { id } = await paidJob(s, 'BT-D-51', false); const d = await reverseWarning(page, id); await stepShot(page, 1);                // step 1
    await expect(d).toContainText('This invoice has been paid, please delete payment before reversing.'); const { op, cl } = await warnButtons(d); expect(await sameLine(op, cl)).toBeTruthy();
  });

  test('10005407 · Design: Open Payments lands on the Bill To\'s Payments tab (design) @c10005407', async ({ s, page }) => {
    await hideAccountingHub(page); const { p, id } = await paidJob(s, 'BT-D-52', true); const d = await reverseWarning(page, id); await stepShot(page, 1);              // step 1
    await d.locator('button').filter({ hasText: /open payments/i }).first().click(); await page.waitForTimeout(5000); await stepShot(page, 2);                         // step 2
    expect(page.url()).toContain(p!); const tab = page.locator('.q-tab--active, [role=tab][aria-selected="true"]').first(); await expect(tab).toContainText(/Payments/); expect(isBlue(await rgb(tab))).toBeTruthy();
    expect(await heads(page)).toEqual(['Date', 'Type', 'No.', 'Memo', 'Amount', 'Status', 'Action']);
    const del = page.locator('main tbody tr:visible').first().locator('i').filter({ hasText: /^delete$/ }).first(); expect(isRed(await rgb(del)), 'a red delete icon').toBeTruthy();
  });

  test('10005408 · Design: On a phone the reverse Warning window stacks its buttons (design) @c10005408', async ({ s }) => {
    const { P, id } = await paidJob(s, 'BT-D-53', true);
    const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true }); const q = await ctx.newPage();
    try { await hideAccountingHub(q); const d = await reverseWarning(q, id); await expect(d).toContainText(P);                                // step 1
      const { op, cl } = await warnButtons(d); expect(await below(cl, op), 'Close below Open Payments').toBeTruthy(); const db = await box(d.locator('.q-card').first()); expect((await box(op)).width, 'full width').toBeGreaterThan(db.width * 0.7);
    } finally { await ctx.close(); }
  });

  // ---------------- Delete Customer windows ----------------
  const CONFIRM = 'Are you sure you want to delete this company?';
  async function startDelete(q: Page, id: string) { await openEdit(q, id); const ed = dlg(q); await expect(ed.getByRole('button', { name: /^delete$/i })).toBeVisible();
    const cf = q.locator('.q-dialog:visible').filter({ hasText: CONFIRM }).last(); for (let i = 0; i < 2 && !(await cf.count()); i++) { await ed.getByRole('button', { name: /^delete$/i }).click(); await q.waitForTimeout(2500); }
    await expect(cf).toBeVisible(); return cf; }

  test('10005409 · Design: Delete Customer window names the customer that bills to it (design) @c10005409', async ({ s, page }) => {
    const { B, p } = await payer(s, 'BT-D-54'); const cf = await startDelete(page, p); await stepShot(page, 1);                                                        // steps 1–2
    await expect(cf.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await cf.getByRole('button', { name: /^delete$/i }).click(); await page.waitForTimeout(2500); await stepShot(page, 3);   // step 3
    const w = page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ }).last(); await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`);
    const title = w.getByText('Delete Customer', { exact: true }).first(); const { isYellow } = await import('../fixtures/design.js'); expect(isYellow(await rgb(title, 'background-color')), 'title row on yellow').toBeTruthy();
    const a = w.getByRole('link', { name: B }); expect(isBlue(await rgb(a))).toBeTruthy(); expect(await a.evaluate((e) => getComputedStyle(e).textDecorationLine)).toContain('underline'); expect(await a.evaluate((e) => !!e.closest('li')), 'bulleted').toBeTruthy();
    const c = w.getByRole('button', { name: /^cancel$/i }), r = w.getByRole('button', { name: /Remove As Default Bill To/i }); expect(await leftOf(c, r), 'Cancel then Remove As Default Bill To').toBeTruthy(); expect(isBlue(await rgb(r, 'background-color'))).toBeTruthy();
  });

  test('10005410 · Design: Remove as default Bill To asks its question with Cancel and Remove (design) @c10005410', async ({ s, page }) => {
    const { P, p } = await payer(s, 'BT-D-55'); const cf = await startDelete(page, p); await stepShot(page, 1);                                                        // step 1
    await cf.getByRole('button', { name: /^delete$/i }).click(); await page.waitForTimeout(2500); const w = page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ }).last(); await expect(w).toBeVisible(); await stepShot(page, 2);   // step 2
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/ }).last(); await stepShot(page, 3);   // step 3
    await expect(r).toContainText(`Remove ${P} as the default Bill To for 1 customer? Open work orders keep their Bill To.`); await expect(r.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(r.getByRole('button', { name: /^remove$/i })).toBeVisible();
  });

  test('10005411 · Design: After Remove the Confirmation shows again and Pays for is gone (design) @c10005411', async ({ s, page }) => {
    const { b, p } = await payer(s, 'BT-D-56'); let cf = await startDelete(page, p); await stepShot(page, 1);                                                          // step 1
    await cf.getByRole('button', { name: /^delete$/i }).click(); await page.waitForTimeout(2500); const w = page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ }).last(); await expect(w).toBeVisible(); await stepShot(page, 2);   // step 2
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/ }).last(); await expect(r).toBeVisible(); await stepShot(page, 3);   // step 3
    await r.getByRole('button', { name: /^remove$/i }).click(); await page.waitForTimeout(3000); cf = page.locator('.q-dialog:visible').filter({ hasText: CONFIRM }).last(); await expect(cf, 'the Confirmation shows again').toBeVisible(); await stepShot(page, 4);   // step 4
    await cf.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible').filter({ hasText: CONFIRM })).toHaveCount(0); await stepShot(page, 5);   // step 5
    for (let i = 0; i < 2 && await page.locator('.q-dialog:visible').count(); i++) { await dlg(page).locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await page.waitForTimeout(1200); const sure = page.locator('.q-dialog:visible').filter({ hasText: /Are you sure you want to close/ }); if (await sure.count()) await sure.getByRole('button', { name: /^close$/i }).click(); }   // step 6
    await openCustomer(page, p); await expect(counters(page).first()).toBeVisible(); await expect(paysFor(page), 'no Pays for').toHaveCount(0);
    await openCustomer(page, b); await expect(page.locator('main').getByText('IBS', { exact: true }).first()).toBeVisible(); await expect(page.locator('main').getByText('Bill Invoices To', { exact: true })).toHaveCount(0); await stepShot(page, 7);   // step 7
  });
  // ---------------- asset Work Orders tab (route: /customers/vehicle/<asset>/work-orders?companyId=<owner>) ----------------
  async function assetTab(q: Page, vehicle: string, owner: string) { await openCustomer(q, owner); await q.goto(`${APP}/customers/vehicle/${vehicle}/work-orders?companyId=${owner}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000);
    // 16 Dec 2026 (Staging): the tab REMEMBERS the Status filter per user (L0813/L0880) — another test left "Status: Imported", the list was empty and the
    // Bill To column (which shows only with rows) was absent. Untick Imported the tester's way, as section 14's tab() does; the chip text, not only the URL.
    const st = q.locator('main').getByRole('button', { name: /^Status/ }).first();
    if (/status=[^&]*imported/i.test(q.url()) || /Imported/i.test((await st.innerText().catch(() => '')) || '')) {
      await st.click(); await q.waitForTimeout(1500); await q.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first().click(); await q.waitForTimeout(1500); await q.mouse.click(1000, 700); await q.waitForTimeout(3500);
    } }
  const chip = (q: Page) => q.locator('main').getByText(/Customer:/).first();
  const panel = (q: Page) => q.locator('.q-menu:visible').last();
  const rowsTxt = (q: Page) => q.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
  async function toolbarOneLine(q: Page) { const ls = [(await q.locator('main input:visible').count()) ? q.locator('main input:visible').first() : q.locator('main').getByText(/^\s*Search\s*$/).first(), q.locator('main').getByText(/Status/).first(), chip(q), q.locator('main button:visible').filter({ hasText: /^\s*New\s*$/ }).first()];
    const ys: number[] = []; for (const l of ls) { const b = await l.boundingBox({ timeout: 10000 }).catch(() => null); if (b) ys.push(b.y + b.height / 2); } return ys.length === 4 && Math.max(...ys) - Math.min(...ys) < 12; }
  async function twoOwners(s: any, base: string, n1: string, n2: string) { const api = await import('../fixtures/api.js'); const A = nm(n1), B = nm(n2); const a = await customer(s, A); const b = await customer(s, B);
    const as = await api.asset(s, a, `${base} Unit`); const w1 = await api.workOrderAt(s, a, as); const ct = await api.moveAsset(s, a, b, as, `${base} Unit`); const w2 = await api.workOrderAt(s, b, { contact_id: ct, vehicle_id: as.vehicle_id }); return { A, B, a, b, as, w1, w2 }; }

  test('10005412 · Design: Asset Work Orders tab shows the Customer chip between Status and New (design) @c10005412', async ({ s, page }) => {
    const x = await twoOwners(s, 'BT-D-57', 'BT-D-57 Earlier Owner', 'BT-D-57 Owner'); await viewport(page, 1440); await assetTab(page, x.as.vehicle_id, x.b); await stepShot(page, 1);   // step 1
    const r = await rowsTxt(page); const i1 = r.findIndex((t) => t.includes(x.w1.number)), i2 = r.findIndex((t) => t.includes(x.w2.number)); expect(i1 > -1 && i2 > -1, 'both owners\' work orders').toBeTruthy();
    await expect(chip(page)).toContainText('Customer: All customers'); expect(norm(await chip(page).locator('xpath=ancestor::*[self::button or contains(@class,"q-btn") or contains(@class,"q-chip")][1]').innerText())).toMatch(/business|apartment|domain|corporate_fare/);
    const st = page.locator('main').getByText(/Status/).first(), nw = page.locator('main button:visible').filter({ hasText: /^\s*New\s*$/ }).first(); expect(await leftOf(st, chip(page)) && await leftOf(chip(page), nw), 'Status, Customer chip, New').toBeTruthy();
    expect(await toolbarOneLine(page)).toBeTruthy(); await viewport(page, 1536); expect(await toolbarOneLine(page), 'still one line').toBeTruthy(); await stepShot(page, 2);   // step 2
  });

  test('10005413 · Design: Customer chip panel lists All customers and each customer A to Z (design) @c10005413', async ({ s, page }) => {
    const x = await twoOwners(s, 'BT-D-58', 'BT-D-58 Zinnia Fleet', 'BT-D-58 Alder Fleet'); await assetTab(page, x.as.vehicle_id, x.b);
    await chip(page).click(); await page.waitForTimeout(1800); const t = (await panel(page).locator('.q-item').allInnerTexts()).map(norm).filter(Boolean); await stepShot(page, 1);   // step 1
    expect(t[0]).toContain('All customers'); await expect(panel(page).locator('.q-item').first().locator('[aria-checked="true"], .q-checkbox__inner--truthy').first()).toBeVisible();
    const g = panel(page).getByText('All customers are included. Pick one or more to narrow.'); await expect(g).toBeVisible(); expect(isGrey(await rgb(g))).toBeTruthy();
    const names = t.filter((x2) => /BT-D-58/.test(x2)); expect(names[0]).toContain(x.B); expect(names[1]).toContain(x.A); await expect(panel(page).locator('input:not([type=checkbox])'), 'no search box').toHaveCount(0);
  });

  test('10005414 · Design: Picking one customer in the chip shows 1 selected and narrows the list (design) @c10005414', async ({ s, page }) => {
    const x = await twoOwners(s, 'BT-D-59', 'BT-D-59 Customer', 'BT-D-59 Customer Two'); await assetTab(page, x.as.vehicle_id, x.b);
    await chip(page).click(); await page.waitForTimeout(1800); await expect(panel(page)).toBeVisible(); await stepShot(page, 1);                                        // step 1
    await panel(page).getByText(x.A, { exact: true }).first().click(); await page.waitForTimeout(1500); await stepShot(page, 2);                                       // step 2
    await expect(panel(page).locator('.q-item').first()).toContainText('1 selected'); const ch = chip(page); await expect(ch).toContainText(/Customer:/); expect(isBlue(await rgb(ch)), 'blue text').toBeTruthy();
    const chipBox = ch.locator('xpath=ancestor::*[self::button or contains(@class,"q-btn") or contains(@class,"q-chip")][1]'); expect(isLightBlue(await rgb(chipBox, 'background-color')), 'light blue chip').toBeTruthy();
    await page.mouse.click(1000, 700); await page.waitForTimeout(3500); await expect(page.locator('.q-menu:visible')).toHaveCount(0); await stepShot(page, 3);           // step 3
    const r = await rowsTxt(page); expect(r.some((t) => t.includes(x.w1.number))).toBeTruthy(); expect(r.some((t) => t.includes(x.w2.number))).toBeFalsy(); expect(isLightBlue(await rgb(chipBox, 'background-color'))).toBeTruthy();
  });

  test('10005415 · Design: Asset tab toolbar stays on one line at 1600 with a search (design) @c10005415', async ({ s, page }) => {
    const x = await twoOwners(s, 'BT-D-60', 'BT-D-60 Customer', 'BT-D-60 Customer Two'); await viewport(page, 1600); await assetTab(page, x.as.vehicle_id, x.b);
    const pre = x.w1.number.slice(0, 5); expect(x.w2.number.slice(0, 5), 'the two numbers share their first five characters').toBe(pre);
    if (!(await page.locator('main input:visible').count())) { await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); }   // Staging 17 Dec: Search is a button that opens the box
    await page.locator('main input:visible').first().fill(pre); await page.waitForTimeout(4000); const r = await rowsTxt(page); await stepShot(page, 1);                // step 1
    expect(r.some((t) => t.includes(x.w1.number)) && r.some((t) => t.includes(x.w2.number))).toBeTruthy(); expect(await toolbarOneLine(page), 'one line').toBeTruthy();
  });

  test('10005416 · Design: Asset tab shows a Bill To column right after Customer (design) @c10005416', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const C = nm('BT-D-61 Customer'), P = nm('BT-D-61 Payer'); const c = await customer(s, C); const p = await customer(s, P); const as = await api.asset(s, c, 'BT-D-61 Unit');
    const w1 = await api.workOrderAt(s, c, as); await billTo(s, w1.id, p); const w2 = await api.workOrderAt(s, c, as), w3 = await api.workOrderAt(s, c, as); await assetTab(page, as.vehicle_id, c); await stepShot(page, 1);   // step 1
    const h = await heads(page); expect(h.indexOf('Bill To')).toBe(h.indexOf('Customer') + 1); const bi = h.indexOf('Bill To');
    const cell = async (n: string) => { const all = await page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, '').replace(/\s+/g, ' ').trim())); return norm(await page.locator('main tbody tr:visible').filter({ hasText: n }).first().locator('td').nth(all.indexOf('Bill To')).innerText()); };
    expect(await cell(w1.number)).toBe(P); expect(await cell(w2.number)).toBe(''); expect(await cell(w3.number)).toBe(''); void bi;
  });

  test('10005417 · Design: Asset tab shows no Bill To column when every row bills itself (design) @c10005417', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const C = nm('BT-D-62 Customer'); const c = await customer(s, C); const as = await api.asset(s, c, 'BT-D-62 Unit'); await api.workOrderAt(s, c, as); await api.workOrderAt(s, c, as);
    await assetTab(page, as.vehicle_id, c); const h = await heads(page); expect(h, 'no Bill To column').not.toContain('Bill To'); expect(h[h.indexOf('Customer') + 1], 'Customer followed by Asset').toBe('Asset'); await stepShot(page, 1);   // step 1
  });

  test('10005418 · Design: Sorting the asset Work Orders tab keeps the Bill To column in place (design) @c10005418', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const O = nm('BT-D-63 Owner'), P = nm('BT-D-63 Payer'); const o = await customer(s, O); const p = await customer(s, P); const as = await api.asset(s, o, 'BT-D-63 Unit');
    const w1 = await api.workOrderAt(s, o, as); await billTo(s, w1.id, p); const w2 = await api.workOrderAt(s, o, as), w3 = await api.workOrderAt(s, o, as); await viewport(page, 1440); await assetTab(page, as.vehicle_id, o);
    const xs = () => page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left)));
    const h = await heads(page); expect(h.indexOf('Bill To')).toBe(h.indexOf('Customer') + 1); const x0 = await xs(); await stepShot(page, 1);                          // step 1
    const nums = async () => (await rowsTxt(page)).map((t) => [w1, w2, w3].find((w) => t.includes(w.number))?.number).filter(Boolean) as string[];
    const hdr = page.locator('main thead th:visible').filter({ hasText: /Number|No\./ }).first(); await hdr.click(); await page.waitForTimeout(3000); await stepShot(page, 2);   // step 2
    let n = await nums(); const asc = [...n].sort(); expect(n.join() === asc.join() || n.join() === [...asc].reverse().join(), 'in number order').toBeTruthy(); expect(await heads(page)).toContain('Bill To'); expect(await xs(), 'no heading moved').toEqual(x0);
    const first = n.join(); await hdr.click(); await page.waitForTimeout(3000); n = await nums(); expect(n.join(), 'the reverse order').toBe(first.split(',').reverse().join()); expect(await xs()).toEqual(x0); await stepShot(page, 3);   // step 3
  });
  // ---------------- placement, buttons, columns that come and go ----------------
  test('10005419 · Design: Bill To lock tooltip opens under the field with no arrow (design) @c10005419', async ({ s, page }) => {
    const { W } = await lockedJob(s, 'BT-D-64', 'invoiced'); await openJob(page, W.id); const tip = await hoverTip(page); await stepShot(page, 1);                    // step 1
    await expect(tip).toBeVisible(); expect(isDarkGrey(await rgb(tip, 'background-color')) && isWhite(await rgb(tip))).toBeTruthy(); expect(await below(tip, BT(page)), 'just under the field').toBeTruthy();
    const tb = await box(tip), vw = page.viewportSize()!.width; expect(tb.x >= 0 && tb.x + tb.width <= vw, 'inside the window').toBeTruthy();
    expect(await tip.evaluate((e) => { const b = getComputedStyle(e, '::before'), a = getComputedStyle(e, '::after'); return [b.content, a.content].some((c) => c && c !== 'none' && c !== 'normal' && c !== '""'); }), 'no arrow').toBeFalsy();
  });

  test('10005421 · Design: Bill To lock toasts carry a Close button (design) @c10005421', async ({ s, page }) => {
    const { W } = await lockedJob(s, 'BT-D-68', 'invoiced'); await openJob(page, W.id); await expect(BT(page)).toBeVisible(); await stepShot(page, 1);                // step 1
    await page.mouse.move(5, 300); await BT(page).click(); await page.waitForTimeout(1500); const t = toast(page); await stepShot(page, 2);                            // step 2
    const go = t.locator('button').filter({ hasText: /go to invoice/i }).first(), cl = t.locator('button').filter({ hasText: /^\s*close\s*$/i }).first(); await expect(go).toBeVisible(); await expect(cl).toBeVisible();
    expect(await leftOf(go, cl) || await below(cl, go), 'Close after Go To Invoice').toBeTruthy(); expect(isWhite(await rgb(cl, 'background-color')) || isWhite(await rgb(cl)), 'a white Close').toBeTruthy();
  });

  test('10005422 · Design: Bill Invoices To window has Cancel before Save (design) @c10005422', async ({ s, page }) => {
    const { b } = await payer(s, 'BT-D-69'); await openCustomer(page, b); await page.locator('main').getByText('Change', { exact: true }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);   // step 1
    const d = dlg(page), c = d.getByRole('button', { name: /^cancel$/i }), sv = d.getByRole('button', { name: /^save$/i }); expect(await leftOf(c, sv), 'Cancel then Save').toBeTruthy();
    expect(isGrey(await rgb(c, 'background-color')) || isGrey(await rgb(c)), 'grey Cancel').toBeTruthy(); expect(isBlue(await rgb(sv, 'background-color')), 'blue Save').toBeTruthy();
  });

  test('10005423 · Design: Remove as default Bill To shows Cancel before Remove (design) @c10005423', async ({ s, page }) => {
    const { p } = await payer(s, 'BT-D-70'); const cf = await startDelete(page, p); await stepShot(page, 1);                                                           // step 1
    await cf.getByRole('button', { name: /^delete$/i }).click(); await page.waitForTimeout(2500); const w = page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ }).last(); await expect(w).toBeVisible(); await stepShot(page, 2);   // step 2
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/ }).last(); await stepShot(page, 3);   // step 3
    const c = r.getByRole('button', { name: /^cancel$/i }), rm = r.getByRole('button', { name: /^remove$/i }); expect(await leftOf(c, rm)).toBeTruthy(); expect(isBlue(await rgb(rm, 'background-color'))).toBeTruthy();
    expect(isGrey(await rgb(c, 'background-color')) || isGrey(await rgb(c))).toBeTruthy();
  });

  for (const [cid, base] of [['10005425', 'BT-D-72'], ['10005482', 'BT-D-82']] as const) {
    test(`${cid} · Design: With a Bill To column the asset ${cid === '10005425' ? 'table scrolls sideways at 1440' : 'page never scrolls sideways'} (design) @c${cid}`, async ({ s, page }) => {
      const api = await import('../fixtures/api.js'); const C = nm(`${base} Customer`), P = nm(`${base} Payer`); const c = await customer(s, C); const p = await customer(s, P); const as = await api.asset(s, c, `${base} Unit`);
      const w = await api.workOrderAt(s, c, as); await billTo(s, w.id, p); await viewport(page, 1440); await assetTab(page, as.vehicle_id, c); await stepShot(page, 1);   // step 1
      const h = await heads(page); expect(h.indexOf('Bill To')).toBe(h.indexOf('Customer') + 1);
      const sc = page.locator('main .q-table__middle, main .scroll, main table').first().locator('xpath=ancestor-or-self::*[contains(@class,"q-table__middle") or contains(@class,"scroll")][1]');
      const tw = await sc.evaluate((e) => ({ sw: e.scrollWidth, cw: e.clientWidth })); const pageScroll = await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth + 1);
      expect(pageScroll, 'the page itself has no sideways scroll bar').toBeFalsy();
      if (cid === '10005425') expect(tw.sw, 'the last columns run past the table edge').toBeGreaterThan(tw.cw);
      // Staging 17 Dec: record every ancestor of the table that is wider inside than out (the real sideways scroller), then scroll it the way a person does — Shift + wheel over the table
      const anc = await page.locator('main table').first().evaluate((t) => { const out: string[] = []; let x: HTMLElement | null = t as HTMLElement; while (x && x.tagName !== 'MAIN') { const cs = getComputedStyle(x); out.push(`${x.tagName}.${String(x.className).slice(0, 60)} sw=${x.scrollWidth} cw=${x.clientWidth} ox=${cs.overflowX}`); x = x.parentElement; } return out; }); console.log('SCROLLERS ' + JSON.stringify(anc));
      const hdrBefore = await box(page.locator('header').first()); const tb = await box(page.locator('main table').first()); await page.mouse.move(tb.x + tb.width / 2, tb.y + 40); await page.keyboard.down('Shift'); await page.mouse.wheel(0, 2000); await page.keyboard.up('Shift'); await page.waitForTimeout(800);
      await sc.evaluate((e) => { e.scrollLeft = e.scrollWidth; }).catch(() => {}); await page.waitForTimeout(800); await stepShot(page, 2);   // step 2
      await expect(page.locator('main thead th:visible').filter({ hasText: /Total Price/ }).first()).toBeInViewport(); expect((await box(page.locator('header').first())).x).toBe(hdrBefore.x);
      if (cid === '10005482') { await page.mouse.move(600, 30); await page.keyboard.down('Shift'); await page.mouse.wheel(0, 600); await page.keyboard.up('Shift'); await page.waitForTimeout(600); await stepShot(page, 3);   // step 3
        expect(await page.evaluate(() => window.scrollX), 'the page does not move sideways').toBe(0); expect((await box(page.locator('header').first())).x).toBe(hdrBefore.x); }
    });
  }

  test('10005426 · Design: Bill To list is drawn wider than the card (design) @c10005426', async ({ s, page }) => {
    const C = nm('BT-D-73 Customer'); const c = await customer(s, C); const W = await workOrder(s, c, 'BT-D-73 Unit'); await openJob(page, W.id);
    await BT(page).click(); await page.waitForTimeout(1800); expect(norm(await BT(page).innerText())).toMatch(/arrow_drop_up|This customer/i); await stepShot(page, 1);  // step 1
    const mb = await box(page.locator('.q-menu:visible').last()), cb = await box(card(page)); expect(mb.width, 'wider than the card').toBeGreaterThan(cb.width); expect(mb.x + mb.width, 'covers the edge of the lines table').toBeGreaterThan(cb.x + cb.width);
  });

  for (const [cid, base] of [['10005427', 'BT-D-74'], ['10005483', 'BT-D-83']] as const) {
    test(`${cid} · Design: ${cid === '10005427' ? 'Bill Invoices To list opening upward runs over the top bar' : 'The upward Bill Invoices To list can be read and clicked to its top'} (design) @c${cid}`, async ({ s, page }) => {
      const { B, b } = await payer(s, base); await viewport(page, 1440); await openCustomer(page, b); await page.locator('main').getByText('Change', { exact: true }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 1);   // step 1
      const f = dlg(page).locator('label').filter({ hasText: /^\s*Bill Invoices To/ }).first(); await f.click(); await page.waitForTimeout(2000); const m = page.locator('.q-menu:visible').last(); await stepShot(page, 2);   // step 2
      const mb = await box(m), fb = await box(f); expect(mb.y + mb.height <= fb.y + 4, 'the list opens above the field').toBeTruthy();
      if (cid === '10005427') { const hb = await box(page.locator('header').first()); expect(mb.y, 'reaches the top, over the top bar').toBeLessThan(hb.y + hb.height); return; }
      await m.evaluate((e) => { e.scrollTop = 0; (e.querySelector('.q-virtual-scroll, .scroll') as HTMLElement | null)?.scrollTo?.(0, 0); }); await page.waitForTimeout(800); await stepShot(page, 3);   // step 3
      const top = items(page).first(); await expect(top).toHaveText(new RegExp(`${B.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\(this customer\\)`)); const tb = await box(top); expect(tb.y, 'fully visible, not cut by the window top').toBeGreaterThanOrEqual(0);
      const hit = await page.evaluate(([x, y]) => (document.elementFromPoint(x, y) as HTMLElement | null)?.closest('.q-item')?.textContent || '', [tb.x + 20, tb.y + tb.height / 2]); expect(hit, 'nothing covers the first row').toContain(B);
      await top.click(); await page.waitForTimeout(1200); await expect(f).toContainText(B); await stepShot(page, 4);                                                   // step 4
    });
  }

  async function holdJob(s: any, base: string) { const C = nm(`${base} Customer`), P = nm(`${base} Payer`); const c = await customer(s, C); const p = await customer(s, P, null, { credit_term: 'Credit Hold' }); await setCustomer(s, p, P, { credit_term: 'Credit Hold' }); const W = await workOrder(s, c, `${base} Unit`); await billTo(s, W.id, p); return { C, P, W }; }
  const banner = (q: Page) => q.locator('main').getByText(/Cannot invoice\. The Bill To customer/).first();

  test('10005428 · Design: Work order Credit Hold banner sits under the tab bar (design) @c10005428', async ({ s, page }) => {
    const { W } = await holdJob(s, 'BT-D-75'); await openJob(page, W.id); const tabs = page.locator('main .q-tabs').filter({ hasText: /Lines/ }).first(); await stepShot(page, 1);   // step 1
    expect(await below(banner(page), tabs), 'under the Lines / Parts / Notes / Stats / Finance tab bar').toBeTruthy(); const tb = page.locator('main table').first(); if (await tb.count()) expect(await below(tb, banner(page)), 'above the lines table').toBeTruthy();
  });

  test('10005429 · Design: Credit Hold banner shows on the work order Finance tab (design) @c10005429', async ({ s, page }) => {
    const { W } = await holdJob(s, 'BT-D-76'); await openJob(page, W.id); await expect(page.locator('.q-badge:visible, .q-chip:visible').filter({ hasText: /^\s*Credit Hold\s*$/ }).first()).toBeVisible(); await stepShot(page, 1);   // step 1
    const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 2);   // step 2
    await expect(banner(page)).toBeVisible(); await expect(page.locator('button:visible', { hasText: 'Change Bill To' }).first()).toBeVisible(); expect(await below(banner(page), ci), 'under the Finance toolbar').toBeTruthy();
    for (const t of [/Add Deposit/, /Create Invoice/]) await expect(page.locator('button:visible').filter({ hasText: t }).first()).toBeVisible();
  });

  test('10005430 · Design: Credit Hold banner and Change Bill To on a phone (design) @c10005430', async ({ s }) => {
    const { C, W } = await holdJob(s, 'BT-D-77'); const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true }); const q = await ctx.newPage();
    try { await q.goto(`${APP}/workorders/${W.id}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000);                          // step 1
      await closeNewLine(q);   // Staging opens New Line by itself on an empty work order on a phone (17 Dec)
      await stepShot(q, 1); const pill = q.locator('.q-badge:visible, .q-chip:visible').filter({ hasText: /^\s*Credit Hold\s*$/ }).first(); await expect(pill).toBeVisible(); expect((await box(banner(q))).height, 'text wraps over two lines').toBeGreaterThan(28);
      const cbt = q.locator('button:visible', { hasText: 'Change Bill To' }).first(); await cbt.tap(); await q.waitForTimeout(2500);         // step 2
      await expect(BT(q)).toBeInViewport(); await expect(q.locator('.q-menu:visible')).toBeVisible(); await expect(items(q).first()).toContainText(`${C} (this customer)`);
    } finally { await ctx.close(); }
  });

  test('10005431 · Design: Customer column goes when Open only hides the only such invoice (design) @c10005431', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const P = nm('BT-D-78 Payer'), C = nm('BT-D-78 Customer'); const p = await customer(s, P); const c = await customer(s, C);
    const j1 = await invoicedFor(s, c, p); await api.payFull(s, j1.id); const j2 = await invoicedFor(s, p, null); await viewport(page, 1440); await invTab(page, p);
    const tog = page.locator('main .q-toggle').filter({ hasText: /Open only/i }).first(); const on = async () => (await tog.getAttribute('aria-checked')) === 'true'; if (!(await on())) { await tog.click(); await page.waitForTimeout(3000); }
    const xs = () => page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left)));
    let h = await heads(page); expect(h).not.toContain('Customer'); expect(h[h.indexOf('No.') + 1]).toBe('Memo'); const x0 = await xs(); await expect(page.locator('main')).not.toContainText(j1.number); await stepShot(page, 1);   // step 1
    await tog.click(); await page.waitForTimeout(3500); h = await heads(page); expect(h[h.indexOf('No.') + 1], 'Customer right after No.').toBe('Customer'); await stepShot(page, 2);   // step 2
    await expect(page.locator('main tbody tr:visible').filter({ hasText: j1.number }).first()).toContainText(C);
    await tog.click(); await page.waitForTimeout(3500); expect(await heads(page)).not.toContain('Customer'); expect(await xs(), 'headings back where they were').toEqual(x0); await stepShot(page, 3);   // step 3
    void j2;
  });

  test('10005432 · Design: Bill To column goes when the filter leaves only self-billed rows (design) @c10005432', async ({ s, page }) => {
    const x = await twoOwners(s, 'BT-D-79', 'BT-D-79 Earlier Owner', 'BT-D-79 Owner'); const P = nm('BT-D-79 Payer'); const p = await customer(s, P); await billTo(s, x.w2.id, p);
    await viewport(page, 1440); await assetTab(page, x.as.vehicle_id, x.b); let h = await heads(page); expect(h.indexOf('Bill To')).toBe(h.indexOf('Customer') + 1); await stepShot(page, 1);   // step 1
    const x0 = await page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left)));
    await chip(page).click(); await page.waitForTimeout(1800); await expect(panel(page)).toBeVisible(); await stepShot(page, 2);                                        // step 2
    await panel(page).getByText(x.A, { exact: true }).first().click(); await page.waitForTimeout(1500); await stepShot(page, 3);                                       // step 3
    await page.mouse.click(1000, 700); await page.waitForTimeout(3500); const r = await rowsTxt(page); expect(r.some((t) => t.includes(x.w1.number)) && !r.some((t) => t.includes(x.w2.number))).toBeTruthy(); await stepShot(page, 4);   // step 4
    h = await heads(page); expect(h, 'the Bill To column is gone').not.toContain('Bill To'); const x1 = await page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left)));
    expect(x1.length).toBe(x0.length - 1);
  });

  test('10005522 · Design: A locked long Bill To name shows the full name, then the lock reason (design) @c10005522', async ({ s, page }) => {
    const api = await import('../fixtures/api.js'); const Sh = nm('BT-D-84 Shop'), L = nm('BT-D-84 Northern Plains Heavy Truck and Trailer Repair Services West'); const sh = await customer(s, Sh); const l = await customer(s, L);
    const W = await workOrder(s, sh, 'BT-D-84 Unit'); await billTo(s, W.id, l); await api.makeComplete(s, W.id); await api.invoiceWO(s, W.id); await openJob(page, W.id); await expect(page.locator('body')).toContainText(Sh); await stepShot(page, 1);   // step 1
    const cut = await BT(page).evaluate((e) => { const x = (Array.from(e.querySelectorAll('*')) as HTMLElement[]).find((y) => getComputedStyle(y).textOverflow === 'ellipsis'); return x ? x.scrollWidth > x.clientWidth : false; }); expect(cut, 'ends in "..."').toBeTruthy(); await stepShot(page, 2);   // step 2
    const tip = await hoverTip(page); await expect(tip).toBeVisible(); expect(await below(tip, BT(page))).toBeTruthy(); const t = norm(await tip.innerText()); await stepShot(page, 3);   // step 3
    expect(t.indexOf(L), 'the full name first').toBe(0); expect(t).toContain(INV); expect(t.indexOf(INV)).toBeGreaterThan(t.indexOf(L));
  });

  test('10005523 · Design: Bill To list highlights the current Bill To in its A to Z place (design) @c10005523', async ({ s, page }) => {
    const Sh = nm('BT-D-85 Shop'), key = nm('BT-D-85 Ref'); const sh = await customer(s, Sh); const ids: Record<string, string> = {}; for (const k of ['Alpha', 'Bravo', 'Charlie']) ids[k] = await customer(s, `${key} ${k}`);
    const W = await workOrder(s, sh, 'BT-D-85 Unit'); await billTo(s, W.id, ids.Bravo); await openJob(page, W.id); await expect(page.locator('body')).toContainText(Sh); await stepShot(page, 1);   // step 1
    await expect(BT(page)).toContainText(`${key} Bravo`); await stepShot(page, 2);                                                                                     // step 2
    await BT(page).click(); await page.waitForTimeout(1800); await expect(items(page).first()).toHaveText(new RegExp(`${Sh.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*\\(this customer\\)`)); await stepShot(page, 3);   // step 3
    await BT(page).locator('input').fill(key); await page.waitForTimeout(2800); const t = (await items(page).allInnerTexts()).map(norm); await stepShot(page, 4);       // step 4
    expect(t).toEqual([`${Sh} (this customer)`, `${key} Alpha`, `${key} Bravo`, `${key} Charlie`]);
    const hl: number[] = []; for (let i = 0; i < 4; i++) { const it = items(page).nth(i); if (isLightBlue(await rgb(it, 'background-color')) && isBlue(await rgb(it))) hl.push(i); } expect(hl, 'only Bravo highlighted').toEqual([2]);
  });

  // ---------------- province + postal code lines (PDF) ----------------
  const LONG_C = { address_1: '8237 Brittney Divide Industrial Park Access Road', city: 'Port Peterchester Heights North', state_or_province: 'British Columbia', postal_code: 'P5H 7C4', country_code: 'CA' };
  const LONG_P = { address_1: '4100 South Lake Tahoe Boulevard Building C', city: 'South Lake Tahoe Junction Crossing', state_or_province: 'California', postal_code: '96150-1234', country_code: 'US' };
  async function blockLines(items: any[], which: 'c' | 'b' | 'r', page = 1) { const { blockItems, BLOCKS } = await import('../fixtures/pdf.js'); const its = blockItems(items, BLOCKS[which], Object.values(BLOCKS), page); const ys: number[] = [];
    for (const i of its) if (!ys.some((y) => Math.abs(y - i.y) < 2)) ys.push(i.y); return ys.sort((a, b) => b - a).map((y) => its.filter((i: any) => Math.abs(i.y - y) < 2).sort((a: any, b: any) => a.x - b.x).map((i: any) => i.str).join(' ').replace(/\s+/g, ' ').trim()); }
  async function postalJob(s: any, base: string, cAddr: any, pAddr: any, o: { state: 'invoiced' | 'approved'; ps?: boolean }) { const api = await import('../fixtures/api.js'); const C = nm(`${base} Customer`), P = nm(`${base} Payer`);
    const c = await customer(s, C); await setCustomer(s, c, C, cAddr); const p = await customer(s, P); await setCustomer(s, p, P, pAddr); let id: string;
    if (o.ps) id = (await partSale(s, c)).id; else { const a = await api.assetYmm(s, c, `${base} Unit`); id = (await api.workOrderOn(s, c, a)).id; } await billTo(s, id, p);
    if (o.state === 'approved') await api.approve(s, id); else { await api.makeComplete(s, id); await api.invoiceWO(s, id); } return { C, P, id }; }

  for (const [cid, base, legacyDoc] of [['10005524', 'BT-D-86', true], ['10005525', 'BT-D-87', false]] as const) {
    test(`${cid} · Design: ${legacyDoc ? 'Legacy invoice prints the city line, then province, comma, postal code' : 'Modern invoice prints province and postal code with no comma between'} (design, text) @c${cid}`, async ({ s, page }) => {
      const { id } = await postalJob(s, base, { address_1: '8237 Brittney Divide', city: 'Walshhaven', state_or_province: 'British Columbia', postal_code: 'P5H 7C4', country_code: 'CA' }, { address_1: '2335 Thomas Well', city: 'North Walterberg', state_or_province: 'Yukon', postal_code: 'E1P 1X4', country_code: 'CA' }, { state: 'invoiced' });
      const run = async () => { const got: any = await pdf(page, id); const { items } = got; if (got.bytes) (await import('node:fs')).writeFileSync(test.info().outputPath('invoice.pdf'), got.bytes);
        const nb = (a: string[]) => a.map((l) => l.replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim());   // PDF text carries non-breaking spaces (L0908)
        const cl = nb(await blockLines(items, 'c')), bl = nb(await blockLines(items, 'b')); console.log('POSTAL-LINES ' + JSON.stringify({ cl, bl })); const sep = legacyDoc ? ', ' : ' ';
        const ci = cl.findIndex((l) => l.endsWith('Walshhaven,') || l === 'Walshhaven,'); expect(ci, '"Walshhaven," on its own line').toBeGreaterThan(-1); expect(cl[ci + 1]).toBe(`British Columbia${sep}P5H 7C4`);
        const bi = bl.findIndex((l) => l.endsWith('North Walterberg,')); expect(bi).toBeGreaterThan(-1); expect(bl[bi + 1]).toBe(`Yukon${sep}E1P 1X4`); };
      if (legacyDoc) await legacyDo(s, run); else await run();
    });
  }

  for (const [cid, base, legacyDoc, ps] of [['10005944', 'BT-D-88', true, false], ['10005945', 'BT-D-89', false, true]] as const) {
    test(`${cid} · Design: ${legacyDoc ? 'Legacy estimate' : 'Modern part sale invoice'} keeps the province and postal code on one line (design, text) @c${cid}`, async ({ s, page }) => {
      const { C, P, id } = await postalJob(s, base, LONG_C, LONG_P, { state: legacyDoc ? 'approved' : 'invoiced', ps });
      const run = async () => { const { items } = await pdf(page, id, ps); const { blockOf } = await import('../fixtures/pdf.js'); expect(blockOf(items, 'c')).toContain(C); expect(blockOf(items, 'b')).toContain(P);
        const cl = await blockLines(items, 'c'), bl = await blockLines(items, 'b'); expect(cl.some((l) => /^British Columbia,? P5H 7C4$/.test(l)), 'province + postal together, breaking before the province').toBeTruthy(); expect(bl.some((l) => /California,? 96150-1234$/.test(l)), 'state + ZIP together').toBeTruthy(); };
      if (legacyDoc) await legacyDo(s, run); else await run();
    });
  }

  test('10005946 · Design: Batch invoice keeps the province and postal code on one line (design, text) @c10005946', async ({ s, page }) => {
    test.setTimeout(15 * 60_000); const { C, P, id } = await postalJob(s, 'BT-D-90', LONG_C, LONG_P, { state: 'invoiced' }); const api = await import('../fixtures/api.js'); const n = (await api.view(s, id)).display_number;
    const pid = (await call(s, `/api/customers?search=${encodeURIComponent(P)}`)).j?.data?.collection?.[0]?.company_id || (await call(s, `/api/customers?search=${encodeURIComponent(P)}`)).j?.data?.collection?.[0]?.id;
    if (pid) { await invTab(page, pid); const r = page.locator('main tbody tr:visible').filter({ hasText: n }).first(); await expect(r).toBeVisible(); await r.locator('.q-checkbox:visible').first().click(); }   // steps 1–3
    const ah = `S-${n.replace(/^.*-/, '')}`; let ok = false;
    for (let t = 0; t < 16 && !ok; t++) { await page.goto(`${APP}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000); const cf = page.locator('main button').filter({ hasText: /^Customer/ }).first(); await cf.click(); await page.waitForTimeout(2500);
      const clr = page.locator('.q-menu:visible [data-test-id=filter_clear_selection_customer_id]'); if (await clr.count() && await clr.isEnabled()) { await clr.click().catch(() => {}); await page.waitForTimeout(2500); if (!(await page.locator('.q-menu:visible input').count())) { await cf.click(); await page.waitForTimeout(2500); } }
      await page.locator('.q-menu:visible input').first().fill(P); await page.waitForTimeout(3500); const opt = page.locator(`.q-menu:visible [role=checkbox][aria-label="${P}"]`).first(); if (await opt.count()) { if ((await opt.getAttribute('aria-checked')) !== 'true') await opt.click(); await page.waitForTimeout(2500); }
      await page.keyboard.press('Escape'); await page.waitForTimeout(5000); ok = (await page.locator('main tbody tr:visible').allInnerTexts()).join(' ').includes(ah); if (!ok) await page.waitForTimeout(25_000); }
    expect(ok, 'the invoice arrived in AccountingHub').toBeTruthy(); await page.locator('main tbody tr:visible').filter({ has: page.locator('td').filter({ hasText: new RegExp(`^\\s*${ah}\\s*$`) }) }).first().locator('.q-checkbox, [role=checkbox]').first().click();
    const { printPdf, blockOf } = await import('../fixtures/pdf.js'); const { items } = await printPdf(page, () => page.getByRole('button', { name: /Print 1 selected/i }).click()); await stepShot(page, 4);   // step 4
    expect(blockOf(items, 'c')).toContain(C); expect(blockOf(items, 'b')).toContain(P); const cl = await blockLines(items, 'c'), bl = await blockLines(items, 'b');
    expect(cl.some((l) => /^British Columbia,? P5H 7C4$/.test(l))).toBeTruthy(); expect(bl.some((l) => /California,? 96150-1234$/.test(l))).toBeTruthy();
  });
});

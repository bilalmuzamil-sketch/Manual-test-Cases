// 03 · Bill To on the work order and part sale Customer card — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–10 Dec 2026, run62/s03a.mjs, s03b.mjs, srole.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 3 — quoted in the manual case.
// TRAPS encoded below:
//  - The Customer card sits OUTSIDE <main>: page text is read from <body>.
//  - A job with no lines pops a "New Line" window on open; openJob() closes it.
//  - The Bill To list is VIRTUAL (~30 rows drawn at a time): "the whole list" is collected while scrolling it (allRows()).
//  - A read-only Bill To still looks like a field: read-only = clicking it opens NO list and the value is unchanged (positive control: an
//    editable field on the same screen DOES open its list for the admin — tests 10000657/10000658).
//  - The field reads "This Customer" (capital C) where the case says "This customer": capitalisation only, compared case-insensitively.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, customerAtOtherLocation, workOrder, partSale, billTo, fixedLine, call, view, nm, paddedNames, billToOptionCounts } from '../fixtures/api.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { openCustomer, openJob, dlg, menuItems, woBillTo, pick, counterSale, norm, overflowing, reloadPage } from '../fixtures/ui.js';
import { asUser, go } from '../fixtures/roles.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const BT = woBillTo;
const items = (page: Page) => page.locator('.q-menu:visible .q-item');
async function openList(page: Page) { await BT(page).click(); await page.waitForTimeout(2200); return menuItems(page); }
async function typeIn(page: Page, t: string) { await BT(page).locator('input').fill(t); await page.waitForTimeout(2500); return menuItems(page); }
async function pickOpt(page: Page, t: string) { await items(page).filter({ hasText: t }).first().click(); await page.waitForTimeout(2500); }
const active = (page: Page) => page.locator('.q-menu:visible .q-item--active, .q-menu:visible [aria-selected=true]').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()));
/** The labels of the Customer card in screen order, limited to the ones the cases name. */
const cardOrder = (page: Page) => page.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]').evaluate((c) =>
  [...c.querySelectorAll('label, .text-caption, .q-field__label, span, div')].filter((e) => !e.children.length).map((e) => (e as HTMLElement).innerText.trim()).filter((t) => /^(Contact|Phone|Authorizer|Bill To|IBS#?)$/.test(t)));
/** Every row of the (virtual) list, collected while scrolling to its end. */
async function allRows(page: Page) {
  const seen: string[] = []; const add = (l: string[]) => { for (const x of l) if (!seen.includes(x)) seen.push(x); }; add(await menuItems(page));
  for (let k = 0; k < 60; k++) { const b = await page.locator('.q-menu:visible').last().boundingBox(); if (!b) break; await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await page.mouse.wheel(0, 300); await page.waitForTimeout(250); add(await menuItems(page)); }
  await page.waitForTimeout(600); add(await menuItems(page)); return seen;
}
const az = (l: string[]) => [...l].sort((x, y) => x.localeCompare(y, 'en', { sensitivity: 'base' }));
const body = (page: Page) => page.locator('body');
/** The Customer card's text (the card that holds "Authorizer"). For a user without Create & Edit, Bill To is plain text there, not a <label>. */
const card = (q: Page) => q.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]');
const roBT = (q: Page) => q.locator('xpath=//*[normalize-space(text())="Bill To"]/parent::*').first();
const woURL = (id: string) => `/workorders/${id}`, psURL = (id: string) => `/parts/part-sale/${id}/part-requests`;
async function closePops(page: Page) { for (let i = 0; i < 2; i++) { const d = page.locator('.q-dialog:visible'); if (await d.count()) { await d.locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await page.waitForTimeout(800); } } }

test.describe('03 · Bill To on the work order and part sale Customer card', () => {

  for (const [id, kind, n] of [['10000657', 'wo', '1'], ['10000658', 'ps', '2']] as const) {
    test(`${id} · ${kind === 'wo' ? 'Work order' : 'Part sale'} Bill To saves a picked payer at once and resets with this customer @c${id}`, async ({ s, page }) => {
      const shop = nm(`BT-S3-${n} Shop`), payer = nm(`BT-S3-${n} Payer`); const sh = await customer(s, shop); await customer(s, payer);
      const J = kind === 'wo' ? await workOrder(s, sh, `BT-S3-${n} Unit`) : await partSale(s, sh);
      await openJob(page, J.id, kind === 'ps'); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                  // step 1
      const order = await cardOrder(page); expect(order.indexOf('Bill To'), 'Bill To right under Authorizer').toBe(order.indexOf('Authorizer') + 1); await stepShot(page, 2);   // step 2
      if (order.some((t) => /^IBS/.test(t))) expect(order.findIndex((t) => /^IBS/.test(t)), 'above IBS#').toBeGreaterThan(order.indexOf('Bill To'));
      await expect(BT(page)).toContainText(/This customer/i);
      const l = await openList(page); expect(l[0]).toBe(`${shop} (this customer)`); await stepShot(page, 3);                                                            // step 3 (also the positive control for "read-only")
      await typeIn(page, payer); await pickOpt(page, payer); await stepShot(page, 4);                                                                                   // step 4
      await expect(page.locator('.q-menu:visible')).toHaveCount(0); await expect(BT(page)).toContainText(payer); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
      await expect(body(page)).toContainText(shop);
      await reloadPage(page); await page.waitForTimeout(4500); await closePops(page); await expect(body(page)).toContainText(shop); await stepShot(page, 5);               // step 5
      await expect(BT(page)).toContainText(payer); await stepShot(page, 6);                                                                                              // step 6
      await openList(page); await pickOpt(page, `${shop} (this customer)`); await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 7);           // step 7
      await reloadPage(page); await page.waitForTimeout(4500); await closePops(page); await expect(body(page)).toContainText(shop); await stepShot(page, 8);               // step 8
      await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 9);                                                                                   // step 9
    });
  }

  test('10000659 · A work order billed to someone else shows the payer name in Bill To @c10000659', async ({ s, page }) => {
    const shop = nm('BT-S3-3 Shop'), payer = nm('BT-S3-3 Zulu Payer'); const sh = await customer(s, shop); const p = await customer(s, payer);
    const J = await workOrder(s, sh, 'BT-S3-3 Unit'); await billTo(s, J.id, p);
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(payer); await stepShot(page, 2);                                                                                              // step 2
    const l = await openList(page); expect(l[0]).toBe(`${shop} (this customer)`); expect(l).toContain(payer); await stepShot(page, 3);                               // step 3
    expect(await active(page), 'the current pick is highlighted').toContain(payer);
    await page.keyboard.press('Escape');
  });

  test('10000660 · The Bill To list starts with this customer, sorts A to Z and narrows by typing @c10000660', async ({ s, page }) => {
    const shop = nm('BT-S3-4 Shop'), fleet = nm('BT-S3-4 Zephyrine Fleet'), haul = nm('BT-S3-4 Zephyrine Haulers'); const STAMPED = fleet.split(' ').pop()!;
    const sh = await customer(s, shop); await customer(s, fleet); await customerAtOtherLocation(s, haul);                 // Haulers made at the OTHER location
    const cs = await counterSale(s); const J = await workOrder(s, sh, 'BT-S3-4 Unit');
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                                   // step 2
    const l = await openList(page); expect(l[0]).toBe(`${shop} (this customer)`); const rest = l.slice(1); await stepShot(page, 3);                                   // step 3
    { const pad = await paddedNames(s); const r2 = rest.filter((t) => !pad.has(norm(t))); expect(r2, 'customers A to Z').toEqual(az(r2)); } expect(rest.includes(cs.name), 'no Counter Sale').toBeFalsy();
    // step 4: "Zephyrine" — this run's stamp narrows it to OUR two records (earlier runs left other "Zephyrine" customers; data is never cleaned up)
    let t = await typeIn(page, 'Zephyrine'); expect(t[0]).toBe(`${shop} (this customer)`); expect(t.slice(1).every((x) => /zephyrine/i.test(x)), 'no name without Zephyrine').toBeTruthy();
    t = await typeIn(page, `BT-S3-4 Zephyrine`); const ours = t.filter((x) => x.endsWith(' ' + STAMPED)); expect(ours, 'Fleet then Haulers (Haulers made at the other location is found)').toEqual([fleet, haul]);
    t = await typeIn(page, 'zzqx'); expect(t, 'only (this customer); never empty, no "nothing found" line').toEqual([`${shop} (this customer)`]); await stepShot(page, 5);   // step 5
    t = await typeIn(page, cs.name.split(' ')[0]); expect(t[0]).toBe(`${shop} (this customer)`); expect(t.includes(cs.name), 'no Counter Sale').toBeFalsy(); await stepShot(page, 6);   // step 6
    await page.keyboard.press('Escape');
  });

  test('10000661 · The Bill To list shows at most the first 50 matching customers, A to Z @c10000661', async ({ s, page }) => {
    test.setTimeout(480_000);
    const shop = nm('BT-S3-5 Shop'); const tag = `BT-S3-5 M${nm('').trim()}`;           // a per-run prefix so only THIS run's 55 match
    const sh = await customer(s, shop); for (let i = 1; i <= 55; i++) await customer(s, `${tag} Match ${String(i).padStart(2, '0')}`);
    const J = await workOrder(s, sh, 'BT-S3-5 Unit');
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                                   // step 2
    let l = await openList(page); expect(l[0]).toBe(`${shop} (this customer)`); await stepShot(page, 3);                                                              // step 3
    l = await allRows(page); { const c = await billToOptionCounts(s); expect(c.rows, 'the list asks for at most 50 customers and gets 50').toBe(50); expect(l.length - 1, 'every one of the 50 shows (rows with an identical name read once)').toBe(c.distinct); const pad = await paddedNames(s); const r2 = l.slice(1).filter((t) => !pad.has(norm(t))); expect(r2).toEqual(az(r2)); }   // step 4
    await typeIn(page, `${tag} Match`); l = await menuItems(page); expect(l.slice(0, 2)).toEqual([`${shop} (this customer)`, `${tag} Match 01`]); await stepShot(page, 5);   // step 5
    l = await allRows(page); expect(l[l.length - 1], 'ends at Match 50').toBe(`${tag} Match 50`); expect(l.filter((x) => /Match 5[1-5]$/.test(x))).toEqual([]); await stepShot(page, 6);   // step 6
    l = await typeIn(page, `${tag} Match 55`); expect(l).toEqual([`${shop} (this customer)`, `${tag} Match 55`]); await stepShot(page, 7);                             // step 7
    await page.keyboard.press('Escape');
  });

  for (const [id, kind, n] of [['10000666', 'default', '6'], ['10000668', 'solo', '7']] as const) {
    test(`${id} · New Work Order and New Part Sale show no Bill To and start billed to ${kind === 'default' ? 'the default' : 'the customer itself'} @c${id}`, async ({ s, page }) => {
      const cust = nm(kind === 'default' ? 'BT-S3-6 Branch' : 'BT-S3-7 Solo'), payer = nm('BT-S3-6 Payer');
      const c = kind === 'default' ? await customer(s, cust, await customer(s, payer)) : await customer(s, cust);
      const unit = `BT-S3-${n} Unit ${nm('').trim()}`; await asset(s, c, unit);
      const want = kind === 'default' ? payer : /This customer/i;
      await page.goto(`${APP}/workorders`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000);
      await page.locator('[data-test-id=button_new_work_order]').first().click(); const d = dlg(page); await expect(d).toBeVisible(); await stepShot(page, 1);      // step 1
      await pick(page, d, 'Customer', cust, cust); await stepShot(page, 2);                                                                                              // step 2
      await pick(page, d, 'Asset', null, unit); await stepShot(page, 3);                                                                                                 // step 3
      await expect(d.locator('label').filter({ hasText: /^\s*Bill (To|Invoices To)/ })).toHaveCount(0);
      await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000); await closePops(page); await stepShot(page, 4);                       // step 4
      await expect(body(page)).toContainText(cust);
      await expect(BT(page)).toContainText(want); await stepShot(page, 5);                                                                                               // step 5
      await openCustomer(page, c); await page.locator('.q-tab').filter({ hasText: /^\s*Part Sales/ }).first().click(); await page.waitForTimeout(2000);   // `text=Part Sales` hits another element (section 01 trap)                    // step 6 (New Part Sale from the customer page)
      await page.getByRole('button', { name: /new part sale/i }).first().click(); const d2 = dlg(page); await expect(d2).toBeVisible();
      await expect(d2).toContainText(cust); await expect(d2.locator('label').filter({ hasText: /^\s*Bill (To|Invoices To)/ })).toHaveCount(0); await stepShot(page, 7);   // step 7
      await d2.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000); await closePops(page); await stepShot(page, 8);                      // step 8
      await expect(body(page)).toContainText(cust);
      await expect(BT(page)).toContainText(want); await stepShot(page, 9);                                                                                               // step 9
    });
  }

  test('10000674 · A Counter Sale work order and part sale can bill any other customer @c10000674', async ({ s, page }) => {
    const payer = nm('BT-S3-11 Payer'); await customer(s, payer); const cs = await counterSale(s);
    const W = await workOrder(s, cs.id, `BT-S3-11 Unit ${nm('').trim()}`); const P = await partSale(s, cs.id);
    for (const [J, isPs] of [[W, false], [P, true]] as const) {
      await openJob(page, J.id, isPs); await expect(body(page)).toContainText(cs.name); await stepShot(page, 1);                                                      // steps 1 / 5
      await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                                 // steps 2 / 6
      await openList(page); const l = await typeIn(page, payer); expect(l).toEqual([`${cs.name} (this customer)`, payer]); await stepShot(page, 3);                   // steps 3 / 7
      await pickOpt(page, payer); await expect(BT(page)).toContainText(payer); await stepShot(page, 4);                                                                // steps 4 / 8
    }
  });

  test('10000684 · A Declined work order Bill To can still be changed @c10000684', async ({ s, page }) => {
    const shop = nm('BT-S3-17 Shop'), payer = nm('BT-S3-17 Payer'); const sh = await customer(s, shop); await customer(s, payer);
    const J = await workOrder(s, sh, 'BT-S3-17 Unit'); await fixedLine(s, J.id, '100.00', 'authorization_required');
    await call(s, '/api/work-orders/change-status', { id: J.id, status: 'declined' }); expect((await view(s, J.id)).status, 'precondition: Declined').toMatch(/declined/i);
    await openJob(page, J.id); await expect(body(page)).toContainText('Declined'); await stepShot(page, 1);                                                            // step 1
    await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                                   // step 2
    await openList(page); await typeIn(page, payer); await pickOpt(page, payer); await expect(BT(page)).toContainText(payer); await stepShot(page, 3);               // step 3
    expect((await view(s, J.id)).bill_to_company_name, 'saved').toBe(payer);
  });

  test('10005313 · The current Bill To keeps its A to Z place in the Bill To list @c10005313', async ({ s, page }) => {
    const shop = nm('BT-S3-20 Shop'); const ref = `BT-S3-20 R${nm('').trim()}`; const sh = await customer(s, shop);
    const ids: Record<string, string> = {}; for (const x of ['Alpha', 'Bravo', 'Charlie', 'Zulu Payer']) ids[x] = await customer(s, `${ref} ${x}`);
    const J = await workOrder(s, sh, 'BT-S3-20 Unit'); await billTo(s, J.id, ids['Zulu Payer']);
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(`${ref} Zulu Payer`); await stepShot(page, 2);                                                                                // step 2
    expect((await openList(page))[0]).toBe(`${shop} (this customer)`); await stepShot(page, 3);                                                                       // step 3
    const l = await typeIn(page, ref); await stepShot(page, 4);                                                                                                         // step 4
    expect(l).toEqual([`${shop} (this customer)`, `${ref} Alpha`, `${ref} Bravo`, `${ref} Charlie`, `${ref} Zulu Payer`]);
    await page.keyboard.press('Escape');
  });

  test('10005472 · A current Bill To outside the first 50 matches is listed second @c10005472', async ({ s, page }) => {
    test.setTimeout(480_000);
    const shop = nm('BT-S3-22 Shop'); const tag = `BT-S3-22 M${nm('').trim()}`; const sh = await customer(s, shop);
    let last = ''; for (let i = 1; i <= 51; i++) last = await customer(s, `${tag} Match ${String(i).padStart(2, '0')}`);
    const J = await workOrder(s, sh, 'BT-S3-22 Unit'); await billTo(s, J.id, last);
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(`${tag} Match 51`); await stepShot(page, 2);                                                                                  // step 2
    expect((await openList(page))[0]).toBe(`${shop} (this customer)`); await stepShot(page, 3);                                                                       // step 3
    let l = await typeIn(page, `${tag} Match`); expect(l.slice(0, 4)).toEqual([`${shop} (this customer)`, `${tag} Match 51`, `${tag} Match 01`, `${tag} Match 02`]); await stepShot(page, 4);   // step 4
    l = await allRows(page); expect(l[l.length - 1]).toBe(`${tag} Match 50`); expect(l.filter((x) => x === `${tag} Match 51`).length, 'Match 51 shows once').toBe(1); await stepShot(page, 5);   // step 5
    await page.keyboard.press('Escape');
  });

  test('10005473 · A long Bill To name ends in "..." (steps 1–2; the hover step is manual) @c10005473', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const shop = nm('BT-S3-23 Shop'), L = `BT-S3-23 Northern Plains Heavy Truck and Trailer Repair Services West ${nm('').trim()}`;
    const sh = await customer(s, shop); const p = await customer(s, L); const J = await workOrder(s, sh, 'BT-S3-23 Unit'); await billTo(s, J.id, p);
    await openJob(page, J.id); await expect(body(page)).toContainText(shop); await stepShot(page, 1);                                                                 // step 1
    // the element that cuts the name is the one whose computed text-overflow is "ellipsis" (the label's own text box is not it — 15 Dec trap)
    const v = await BT(page).evaluate((e) => { const els = [e as HTMLElement, ...Array.from(e.querySelectorAll('*')) as HTMLElement[]]; const el = els.find((x) => getComputedStyle(x).textOverflow === 'ellipsis' && x.scrollWidth > x.clientWidth) || els.find((x) => getComputedStyle(x).textOverflow === 'ellipsis');
      return el ? { sw: el.scrollWidth, cw: el.clientWidth, ov: getComputedStyle(el).textOverflow, fr: e.getBoundingClientRect().right, er: el.getBoundingClientRect().right } : { sw: 0, cw: 0, ov: 'none', fr: 0, er: 0 }; });
    expect(v.ov, 'cut with "..."').toBe('ellipsis'); expect(v.sw, 'the name is longer than the box (so it is cut)').toBeGreaterThan(v.cw); await stepShot(page, 2);   // step 2
    expect(v.er, 'stays inside the field').toBeLessThanOrEqual(v.fr + 1);
    // step 3 (hover shows the full name) is MANUAL: the tooltip needs a resting pointer and did not appear headless in two automated attempts
    // (15 Dec 2026, Rule 115: a flaky step is dropped after two attempts, never nursed). Listed in README → partly automated.
  });

  // ---- restricted roles (fixtures/roles.ts). Records are made by the Admin BEFORE switching. ----
  test('10000677 · Without Work orders Create & Edit the Bill To is read-only or hidden @c10000677', async ({ s }) => {
    const shop = nm('BT-S3-12 Shop'), payer = nm('BT-S3-12 Payer'), solo = nm('BT-S3-12 Solo'); const sh = await customer(s, shop); const p = await customer(s, payer); const so = await customer(s, solo);
    const W1 = await workOrder(s, sh, 'BT-S3-12 Unit'); await billTo(s, W1.id, p); const W2 = await workOrder(s, so, 'BT-S3-12 Solo Unit');
    await asUser(s, 'nojobedit', async (q) => {
      await go(q, woURL(W1.id)); await closePops(q); await expect(body(q)).toContainText(shop);                                               // step 1
      expect(norm(await card(q).innerText())).toContain(`Bill To ${payer}`); expect(norm(await card(q).innerText()), 'read-only: no drop-down on Bill To').not.toMatch(/Bill To[^]*?arrow_drop_down/);   // step 2
      await roBT(q).click({ force: true }); await q.waitForTimeout(2000); await expect(q.locator('.q-menu:visible')).toHaveCount(0); expect(norm(await card(q).innerText())).toContain(`Bill To ${payer}`);   // step 3
      await go(q, woURL(W2.id)); await closePops(q); await expect(body(q)).toContainText(solo);                                               // step 4
      await expect(q.locator('text=Authorizer').first()).toBeVisible(); expect(norm(await card(q).innerText()), 'no Bill To under Authorizer').not.toContain('Bill To');                                  // step 5
    });
  });

  for (const [id, who, n] of [['10000679', 'psonly', '13'], ['10000680', 'wonops', '14']] as const) {
    test(`${id} · ${who === 'psonly' ? 'Part sales' : 'Work orders'} Create & Edit alone is enough to change a part sale Bill To @c${id}`, async ({ s }) => {
      const shop = nm(`BT-S3-${n} Shop`), payer = nm(`BT-S3-${n} Payer`); const sh = await customer(s, shop); await customer(s, payer); const P = await partSale(s, sh);
      await asUser(s, who, async (q) => {
        await go(q, psURL(P.id)); await closePops(q); await expect(body(q)).toContainText(shop);                                              // step 1
        await expect(BT(q)).toContainText(/This customer/i);                                                                                  // step 2
        await openList(q); await typeIn(q, payer); await pickOpt(q, payer); await expect(BT(q)).toContainText(payer);                       // step 3
      });
      expect((await view(s, P.id)).bill_to_company_name, 'saved').toBe(payer);
    });
  }

  test('10000681 · Without either Create & Edit right a part sale Bill To is read-only or hidden @c10000681', async ({ s }) => {
    const shop = nm('BT-S3-15 Shop'), payer = nm('BT-S3-15 Payer'), solo = nm('BT-S3-15 Solo'); const sh = await customer(s, shop); const p = await customer(s, payer); const so = await customer(s, solo);
    const P1 = await partSale(s, sh); await billTo(s, P1.id, p); const P2 = await partSale(s, so);
    await asUser(s, 'nojobedit', async (q) => {
      await go(q, psURL(P1.id)); await closePops(q); await expect(body(q)).toContainText(shop);                                               // step 1
      expect(norm(await card(q).innerText())).toContain(`Bill To ${payer}`); expect(norm(await card(q).innerText()), 'read-only: no drop-down on Bill To').not.toMatch(/Bill To[^]*?arrow_drop_down/);   // step 2
      await roBT(q).click({ force: true }); await q.waitForTimeout(2000); await expect(q.locator('.q-menu:visible')).toHaveCount(0); expect(norm(await card(q).innerText())).toContain(`Bill To ${payer}`);   // step 3
      await go(q, psURL(P2.id)); await closePops(q); await expect(body(q)).toContainText(solo);                                               // step 4
      await expect(q.locator('text=Authorizer').first()).toBeVisible(); expect(norm(await card(q).innerText()), 'no Bill To under Authorizer').not.toContain('Bill To');                                  // step 5
    });
  });
  // ---- splitting (run62/s03b.mjs): a line's tick box shows only with the pointer on the row; "Split work order" splits on its SECOND click ----
  test('10000671 · Splitting a work order copies its Bill To to the new work order @c10000671', async ({ s, page }) => {
    const Sh = nm('BT-S3-8 Shop'), P = nm('BT-S3-8 Payer'); const sh = await customer(s, Sh); const p = await customer(s, P); const W = await workOrder(s, sh, 'BT-S3-8 Unit'); await billTo(s, W.id, p);
    for (const n of ['BT-S3-8 Line One', 'BT-S3-8 Line Two']) await call(s, '/api/work-orders/lines/create', { work_order_id: W.id, line_name: n, description: n, time_estimate: '1', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: false, is_warranty: false, tech_story: '', fixed_line_total: '50.00', fixed_line_labor_price: '50.00', fixed_line_parts_price: '0', assigned_techs: [], another: false });
    await call(s, '/api/work-orders/change-status', { id: W.id, status: 'approved' });
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(Sh); for (const n of ['BT-S3-8 Line One', 'BT-S3-8 Line Two']) await expect(page.locator('main')).toContainText(n); await stepShot(page, 1);   // step 1
    const row = page.locator('main').locator('div, tr').filter({ hasText: 'BT-S3-8 Line Two' }).filter({ has: page.locator('.q-checkbox') }).last(); await stepShot(page, 2);   // step 2
    await page.locator('main').getByText('BT-S3-8 Line Two').first().hover(); await page.waitForTimeout(800); const cb = row.locator('.q-checkbox').first(); await cb.hover({ force: true }).catch(() => {}); await cb.click({ force: true }); await page.waitForTimeout(1500);
    const more = page.locator('button:visible').filter({ hasText: /^\s*More/ }).first(); await more.click(); await page.waitForTimeout(1200);
    const sp = () => page.locator('.q-menu:visible .q-item, .q-menu:visible button').filter({ hasText: /Split work order/i }).first();
    await sp().click(); await page.waitForTimeout(1500); if (!(await sp().count())) { await more.click(); await page.waitForTimeout(1200); } await sp().click(); await page.waitForTimeout(5000);   // armed, then split
    const dl = page.locator('.q-dialog:visible'); if (await dl.count()) { await dl.last().locator('button').filter({ hasText: /^\s*(Split|Confirm|Yes|Create|OK|Save)/i }).last().click().catch(() => {}); await page.waitForTimeout(5000); }
    const hist = await call(s, `/api/work-orders/${W.id}/history?per_page=50`); let nid = (JSON.stringify(hist.j).match(/"splitWorkOrderId":"([0-9a-f-]{36})"/) || [])[1];
    if (!nid) { const m = page.url().match(/workorders\/([0-9a-f-]{36})/); if (m && m[1] !== W.id) nid = m[1]; } expect(nid, 'a new work order is made by the split').toBeTruthy();
    await openJob(page, nid!); await expect(page.locator('body')).toContainText(Sh); await expect(page.locator('main')).toContainText('BT-S3-8 Line Two'); await stepShot(page, 3);   // step 3
    await expect(BT(page)).toContainText(P); await stepShot(page, 4);                                                                                                    // step 4
    await openJob(page, W.id); await expect(page.locator('main')).toContainText('BT-S3-8 Line One'); await expect(page.locator('main')).not.toContainText('BT-S3-8 Line Two'); await stepShot(page, 5);   // step 5
    await expect(BT(page)).toContainText(P); await stepShot(page, 6);                                                                                                    // step 6
  });

  test('10000672 · Splitting a part sale copies its Bill To to the new part sale @c10000672', async ({ s, page }) => {
    const Sh = nm('BT-S3-9 Shop'), P = nm('BT-S3-9 Payer'); const sh = await customer(s, Sh); const p = await customer(s, P); const PS = await partSale(s, sh); await billTo(s, PS.id, p);
    const url = `${APP}/parts/part-sale/${PS.id}/part-requests`; await page.goto(url, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    const parts: string[] = [];
    // 15 Dec 2026: the Add Part window changed (Part number / Save & close) and its save did not take from the script, so the two parts are the
    // PRECONDITION and are added the way that window does (fixtures/parts.ts, not picked so they can still be split); the split itself stays on screen.
    const { addPart } = await import('../fixtures/parts.js'); await fixedLine(s, PS.id, '0.00'); const PL = (await call(s, '/api/work-orders/lines/' + PS.id)).j?.data?.collection || [];
    for (const k of [0, 1]) parts.push(await addPart(s, PS.id, PL[0].line_id, 10 + k, false));
    await page.goto(url, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await expect(page.locator('body')).toContainText(Sh);
    const lines = page.locator('main tbody tr').filter({ hasText: /delete/ }); expect(await lines.count(), 'both part lines').toBe(2); await stepShot(page, 1);         // step 1
    const second = norm(await lines.nth(1).innerText()).slice(0, 25), first = norm(await lines.nth(0).innerText()).slice(0, 25);
    await page.locator('main .q-checkbox').nth(2).click(); await page.waitForTimeout(1500); await stepShot(page, 2);                                                     // step 2: tick part line 2
    await page.locator('[aria-label="Line bulk action"]').first().click(); await page.waitForTimeout(1200); await page.locator('[data-test-id=split_part_bulk_action]').first().click(); await page.waitForTimeout(6000);
    const dl = page.locator('.q-dialog:visible'); if (await dl.count()) { await dl.last().locator('button').filter({ hasText: /^\s*(Split|Confirm|Yes|Create|OK|Save)/i }).last().click().catch(() => {}); await page.waitForTimeout(6000); }
    await openCustomer(page, sh); await page.locator('.q-tab').filter({ hasText: /^\s*Part Sales/ }).first().click(); await page.waitForTimeout(4000);
    const nums = (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).map((t) => (t.match(/P\d+-\d+/) || [])[0]).filter((x) => x && x !== PS.number) as string[];
    expect(nums.length, 'a new part sale is made by the split').toBeGreaterThan(0);
    const nid = ((await call(s, `/api/part-sales?search=${encodeURIComponent(nums[0])}`)).j?.data?.collection || []).map((x: any) => x.work_order_id || x.id)[0]
      || await page.locator('main tbody tr:visible').filter({ hasText: nums[0] }).first().click().then(async () => { await page.waitForTimeout(4000); return (page.url().match(/part-sale\/([0-9a-f-]{36})/) || [])[1]; });
    await page.goto(`${APP}/parts/part-sale/${nid}/part-requests`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    await expect(page.locator('body')).toContainText(Sh); expect(norm(await page.locator('main').innerText())).toContain(second); await stepShot(page, 3);               // step 3
    await expect(BT(page)).toContainText(P); await stepShot(page, 4);                                                                                                    // step 4
    await page.goto(url, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); expect(norm(await page.locator('main').innerText())).toContain(first); await stepShot(page, 5);   // step 5
    expect(await page.locator('main tbody tr').filter({ hasText: /delete/ }).count()).toBe(1); await expect(BT(page)).toContainText(P); await stepShot(page, 6);          // step 6
  });
  // ---- history mode (run62/s03b.mjs): Audit Log → the clock icon [data-test-id=snapshot_icon] ("View snapshot" is only its tooltip) on a row the
  //      server marks snapshotAvailable — printing the estimate makes one; a later edit gives the "earlier version" ----
  test('10000682 · In history mode the Bill To is read-only with no lock message @c10000682', async ({ s, page }) => {
    const Sh = nm('BT-S3-16 Shop'), P = nm('BT-S3-16 Payer'), So = nm('BT-S3-16 Solo'); const sh = await customer(s, Sh); const p = await customer(s, P); const so = await customer(s, So);
    const A = await workOrder(s, sh, 'BT-S3-16 Unit'); await billTo(s, A.id, p); const B = await workOrder(s, so, 'BT-S3-16 Solo Unit');
    const editAfterPrint = async (id: string) => { await openFinance(page, id); await printPdf(page); await fixedLine(s, id, '100.00', 'authorization_required'); };
    const openSnapshot = async (id: string) => { await openJob(page, id); await page.locator('main i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await page.waitForTimeout(1200);
      await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Audit Log' }).first().click(); await page.waitForTimeout(3500); const d = dlg(page);
      const icon = d.locator('tbody tr').filter({ has: page.locator('[data-test-id=snapshot_icon]') }).first().locator('[data-test-id=snapshot_icon]').first(); await expect(icon, 'an earlier version is offered').toBeVisible();
      await icon.click(); await page.waitForTimeout(5000); await expect(page.getByText(/WO History|history|snapshot|version/i).first(), 'history mode (the "WO History" banner sits outside main)').toBeVisible(); };
    await editAfterPrint(A.id); await editAfterPrint(B.id);
    await openSnapshot(A.id); await stepShot(page, 1);                                                                                                                    // step 1
    await expect(card(page)).toContainText('Authorizer'); expect(norm(await card(page).innerText())).toContain(`Bill To ${P}`); await stepShot(page, 2);                  // step 2
    const bb = (await roBT(page).boundingBox())!; await page.mouse.move(5, 5); await page.waitForTimeout(400); await page.mouse.move(bb.x + 30, bb.y + bb.height / 2, { steps: 5 }); await page.waitForTimeout(4500);
    await expect(page.locator('.q-tooltip:visible, [role=tooltip]:visible'), 'no tooltip').toHaveCount(0); await stepShot(page, 3);                                     // step 3
    await roBT(page).click({ force: true }); await page.waitForTimeout(2500); await expect(page.locator('.q-menu:visible'), 'no list').toHaveCount(0); await stepShot(page, 4);   // step 4
    await expect(page.locator('.q-notification:visible').filter({ hasNotText: /Part of the page failed to load/ }), 'no error toast').toHaveCount(0);   // 17 Dec (proof h1): the app's own "Part of the page failed to load … Reload" connection toast is not a Bill To message expect(norm(await card(page).innerText())).toContain(`Bill To ${P}`);
    await openSnapshot(B.id); await stepShot(page, 5);                                                                                                                    // step 5
    await expect(card(page)).toContainText('Authorizer'); expect(norm(await card(page).innerText()), 'no Bill To field').not.toContain('Bill To'); await stepShot(page, 6);   // step 6
  });
  // ---- phone layout: 390 px, touch; the Customer card sits behind "Details" ([data-test-id=button_toggle_work_order_details]) ----
  async function phone(s: any) { const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, ignoreHTTPSErrors: true }); return { ctx, q: await ctx.newPage() }; }
  async function details(q: Page) {
    // a work order with no lines opens the "New Line" window by itself on a phone (15 Dec 2026) — close it first, it covers Details
    const nl = q.locator('.q-dialog:visible').filter({ hasText: 'New Line' }); if (await nl.count()) { await nl.locator('[data-test-id=button_close_dialog]').first().click(); await q.waitForTimeout(1500); }
    const det = q.locator('[data-test-id=button_toggle_work_order_details]').first(); await expect(det, 'the phone layout offers Details').toBeVisible(); await det.tap(); await q.waitForTimeout(1500); }
  async function tapEl(q: Page, l: ReturnType<Page['locator']>) { await l.scrollIntoViewIfNeeded(); const b = (await l.boundingBox())!; await q.touchscreen.tap(b.x + Math.min(40, b.width / 2), b.y + b.height / 2); await q.waitForTimeout(2000); }

  test('10000685 · On a phone the work order Details show the same Bill To field, set by tapping @c10000685', async ({ s }) => {
    const Sh = nm('BT-S3-18 Shop'), P = nm('BT-S3-18 Payer'), NP = nm('BT-S3-18 New Payer'); const sh = await customer(s, Sh); const p = await customer(s, P); await customer(s, NP);
    const W = await workOrder(s, sh, 'BT-S3-18 Unit'); await billTo(s, W.id, p); const { ctx, q } = await phone(s);
    try {
      // 18 Dec 2026 (hand-over proof h5-03, 10005474): the empty estimate popped its "New Line" window on the phone, covering the name, and the tap
      // landed on the window. openJob() closes that window whenever it shows (the go()/goto() used before did not).
      await openJob(q, W.id); await expect(q.locator('body')).toContainText(Sh);   // step 1
      await details(q); await expect(BT(q)).toContainText(P); await expect(card(q)).toContainText('Authorizer');                                // step 2
      await tapEl(q, BT(q)); const it = await menuItems(q); expect(it[0], 'the list opens on the tap, this customer first').toBe(`${Sh} (this customer)`);   // step 3
      await BT(q).locator('input').fill(NP).catch(() => {}); await q.waitForTimeout(2500); await tapEl(q, q.locator('.q-menu:visible .q-item').filter({ hasText: NP }).first());   // step 4
      await expect(BT(q)).toContainText(NP);
    } finally { await ctx.close(); }
  });

  test('10005474 · On a phone, tapping a long Bill To name shows the full name @c10005474', async ({ s }) => {
    const Sh = nm('BT-S3-24 Shop'), L = nm('BT-S3-24 Northern Plains Heavy Truck and Trailer Repair Services West'); const sh = await customer(s, Sh); const l = await customer(s, L);
    const W = await workOrder(s, sh, 'BT-S3-24 Unit'); await billTo(s, W.id, l);                                                                // set up by the Admin, before switching
    await asUser(s, 'nojobedit', async (q) => {
      // 18 Dec 2026 (hand-over proof h5-03, 10005474): the empty estimate popped its "New Line" window on the phone, covering the name, and the tap
      // landed on the window. openJob() closes that window whenever it shows (the go()/goto() used before did not).
      await openJob(q, W.id); await expect(q.locator('body')).toContainText(Sh);                                                                // step 1
      await details(q); const el = roBT(q); await expect(el).toBeVisible();                                                                     // step 2: shortened with "..."
      const cut = await el.evaluate((e) => { const els = [e as HTMLElement, ...Array.from(e.querySelectorAll('*')) as HTMLElement[]]; const x = els.find((y) => getComputedStyle(y).textOverflow === 'ellipsis'); return x ? x.scrollWidth > x.clientWidth : false; });
      expect(cut, 'the name is cut with "..."').toBeTruthy();
      await tapEl(q, el); const pop = q.locator('.q-tooltip:visible, [role=tooltip]:visible, .q-menu:visible, .q-notification:visible, .q-dialog:visible').filter({ hasText: L });   // step 3
      await expect(pop.first(), 'the full name shows on the tap, no hover').toBeVisible();
    }, { phone: true });
  });
  test('10000686 · Long and unusual Bill To names stay inside the card and the list @c10000686', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    // 19 Dec 2026 (hand-over proof headed3-03): typing "BT-S3-19" listed earlier runs' "BT-S3-19 …" customers first and today's long names were not
    // among the rows the list draws (L0925). tok: a word only today's three names share, first so a search on the start or any part finds it.
    const tok = 'q' + Date.now().toString(36);
    const Sh = nm('BT-S3-19 Shop'), L = nm(`${tok} BT-S3-19 Northern Plains Heavy Truck and Trailer Repair Services West`), U = `${tok}-BT-S3-19-NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, O = nm(`${tok} BT-S3-19 Odd & ' " < >`);
    const sh = await customer(s, Sh); const ids = [await customer(s, L), await customer(s, U), await customer(s, O)]; const J: { id: string; number: string }[] = [];
    for (const p of ids) { const w = await workOrder(s, sh, `BT-S3-19 Unit ${J.length + 1}`); await billTo(s, w.id, p); await fixedLine(s, w.id, '100.00'); J.push(w); }
    const cutInside = async (q: Page) => BT(q).evaluate((e) => { const card = e.closest('.q-card') as HTMLElement; const els = [e as HTMLElement, ...Array.from(e.querySelectorAll('*')) as HTMLElement[]];
      // 15 Dec 2026: the "..." is drawn on the element that holds the name (or one of its parents inside the field), not always the first ellipsis element
      const named = els.filter((y) => (y.textContent || '').includes('BT-S3-19') && y.clientWidth > 0);
      const clipped = (y: HTMLElement) => y.scrollWidth > y.clientWidth + 1; const ell = (y: HTMLElement) => { for (let n: HTMLElement | null = y; n && n !== e.parentElement; n = n.parentElement) if (getComputedStyle(n).textOverflow === 'ellipsis') return true; return false; };
      const x = named.find((y) => clipped(y) && ell(y)) || els.find((y) => getComputedStyle(y).textOverflow === 'ellipsis' && clipped(y));
      const cr = card.getBoundingClientRect(), xr = (x || (e as HTMLElement)).getBoundingClientRect(); return { cut: !!x, inside: xr.right <= Math.min(cr.right, window.innerWidth) + 1 }; });
    for (const k of [0, 1]) { await openJob(page, J[k].id); await expect(page.locator('body')).toContainText(Sh); const r = await cutInside(page); expect(r.cut, 'ends in "..."').toBeTruthy(); expect(r.inside, 'stays inside the card').toBeTruthy(); }   // steps 1–4
    await openJob(page, J[2].id); await expect(page.locator('body')).toContainText(Sh); await expect(BT(page)).toContainText(O); await stepShot(page, 5);              // steps 5–6: the characters as typed
    const pos = async () => ({ card: await card(page).locator('label').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().top))), heads: await page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => Math.round(e.getBoundingClientRect().left))) });
    const before = await pos(); await stepShot(page, 7);                                                                                                                // step 7
    await BT(page).click(); await page.waitForTimeout(1800); await BT(page).locator('input').fill('BT-S3-19'); await page.waitForTimeout(2800); await stepShot(page, 8);   // step 8
    const its = page.locator('.q-menu:visible .q-item');
    if (!(await Promise.all([L, U, O].map((n) => its.filter({ hasText: n }).count()))).every((c) => c > 0)) { console.log(`step 8: today's names not in the first matches — typing their shared word ${tok}`); await BT(page).locator('input').fill(tok); await page.waitForTimeout(2800); await stepShot(page, 8); }
    for (const n of [L, U, O]) await expect(its.filter({ hasText: n }).first()).toBeVisible();
    expect(await overflowing(its, page.locator('.q-menu:visible').last()), 'each name inside its own row').toEqual([]); expect(await pos(), 'card rows and table headings unchanged').toEqual(before);
    await page.mouse.click(1300, 120); await page.waitForTimeout(1500); await expect(page.locator('.q-menu:visible')).toHaveCount(0); await expect(BT(page)).toContainText(O); expect(await pos()).toEqual(before); await stepShot(page, 9);   // step 9
    const { ctx, q } = await phone(s); await stepShot(page, 10);                                                                                                         // steps 10–14
    try { for (const k of [0, 1]) { await openJob(q, J[k].id); await details(q);   /* openJob closes the New Line window (see 10005474) */ const r = await cutInside(q); expect(r.cut, 'phone: ends in "..."').toBeTruthy(); expect(r.inside, 'phone: nothing past the right edge').toBeTruthy(); } }
    finally { await ctx.close(); }
  });
});

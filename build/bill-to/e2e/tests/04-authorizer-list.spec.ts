// 04 · Authorizer list when someone else pays — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–10 Dec 2026, run62/s04.mjs, s04b.mjs) before it
// was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 4 — quoted in the manual case.
// TRAPS encoded below:
//  - An Authorizer list row is two lines (contact / customer); rows are read as "name / second line" (innerText split on new lines).
//  - The Change Customer two-arrow button is invisible (opacity 0) until the Customer card is hovered.
//  - The estimate/invoice print opens a new tab that headless Chromium cannot render: the PDF is read from the network response (fixtures/pdf.ts).
//  - Work orders made by the seeding carry a non-authorizer contact ("ZZ BillTo"); it never shows in the Authorizer list, which is the point.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, authorizer, workOrder, partSale, billTo, fixedLine, makeComplete, invoiceWO, approve, deposit, view, call, nm } from '../fixtures/api.js';
import { openJob, dlg, menuItems, woBillTo, norm } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const BT = woBillTo;
const AU = (q: Page) => q.locator('label').filter({ hasText: /^\s*Authorizer/ }).first();
const rows = (q: Page) => q.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.split('\n').map((x) => x.trim()).filter(Boolean).join(' / ')));
async function openAu(q: Page) { await AU(q).click(); await q.waitForTimeout(2200); const seen: string[] = [];
  for (let k = 0; k < 8; k++) { for (const x of await rows(q)) if (!seen.includes(x)) seen.push(x); const b = await q.locator('.q-menu:visible').last().boundingBox().catch(() => null); if (!b) break; await q.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await q.mouse.wheel(0, 400); await q.waitForTimeout(300); }
  return seen; }
async function pickBT(q: Page, name: string) { await BT(q).click(); await q.waitForTimeout(1800); await BT(q).locator('input').fill(name); await q.waitForTimeout(2500); await q.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await q.waitForTimeout(3000); }
async function pickAu(q: Page, name: string) { await AU(q).click(); await q.waitForTimeout(2000); const it = q.locator('.q-menu:visible .q-item').filter({ hasText: name }).first();
  for (let k = 0; k < 8 && !(await it.count()); k++) { const b = (await q.locator('.q-menu:visible').last().boundingBox())!; await q.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await q.mouse.wheel(0, 300); await q.waitForTimeout(300); }
  await it.click(); await q.waitForTimeout(2500); }
async function reload(q: Page) { await q.reload({ waitUntil: 'domcontentloaded' }); await q.waitForTimeout(4500); for (let i = 0; i < 2; i++) { const d = q.locator('.q-dialog:visible'); if (await d.count()) { await d.locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await q.waitForTimeout(800); } } }
const body = (q: Page) => q.locator('body');
const toasts = async (q: Page) => norm((await q.locator('.q-notification').allInnerTexts().catch(() => [])).join(' | '));
/** A customer with authorizer contacts; returns ids. Contact names are "<stamp-free name>" so the case's names read as written. */
async function withContacts(s: any, name: string, contacts: string[]) { const id = await customer(s, name); const c: Record<string, string> = {}; for (const cn of contacts) { const [f, ...l] = cn.split(' '); c[cn] = await authorizer(s, id, f, l.join(' ')); } return { id, c }; }

test.describe('04 · Authorizer list when someone else pays', () => {

  test('10000687 · Authorizer shows the customer contacts first, then the payer contacts @c10000687', async ({ s, page }) => {
    const C = nm('BT-S4-1 Customer'), P = nm('BT-S4-1 Payer'); const c = await withContacts(s, C, ['BT-S4-1 Anna', 'BT-S4-1 Abe']); const p = await withContacts(s, P, ['BT-S4-1 Bert', 'BT-S4-1 Bea']);
    const W = await workOrder(s, c.id, 'BT-S4-1 Unit'); await billTo(s, W.id, p.id);
    await openJob(page, W.id); await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                                                                                  // step 2
    const l = await openAu(page); await stepShot(page, 3);                                                                                                              // steps 3–4
    expect(l[0], '"No authorizer" on one line').toBe('No authorizer');
    expect(new Set(l.slice(1, 3)), 'the customer contacts next, with the customer on a second line').toEqual(new Set([`BT-S4-1 Anna / ${C}`, `BT-S4-1 Abe / ${C}`]));
    expect(new Set(l.slice(3, 5)), 'the payer contacts last, with the payer on a second line').toEqual(new Set([`BT-S4-1 Bert / ${P}`, `BT-S4-1 Bea / ${P}`]));
    expect(l.length).toBe(5); await page.keyboard.press('Escape');
  });

  test('10000688 · A payer contact saved as Authorizer prints as the authorizer on the estimate @c10000688', async ({ s, page }) => {
    const C = nm('BT-S4-2 Customer'), P = nm('BT-S4-2 Payer'); const cid = await customer(s, C); const p = await withContacts(s, P, ['BT-S4-2 Bert']);
    const W = await workOrder(s, cid, 'BT-S4-2 Unit'); await billTo(s, W.id, p.id); await fixedLine(s, W.id, '100.00');
    await openJob(page, W.id); await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                                                                                  // step 2
    expect(await openAu(page)).toContain(`BT-S4-2 Bert / ${P}`); await page.keyboard.press('Escape'); await stepShot(page, 3);                                         // step 3
    await pickAu(page, 'BT-S4-2 Bert'); await expect(AU(page)).toContainText('BT-S4-2 Bert'); await stepShot(page, 4);                                               // step 4
    await reload(page); await expect(body(page)).toContainText(C); await stepShot(page, 5);                                                                            // step 5
    await expect(AU(page)).toContainText('BT-S4-2 Bert'); await expect(BT(page)).toContainText(P); await stepShot(page, 6);                                          // step 6
    await openFinance(page, W.id); await expect(body(page)).toContainText(/Estimate/i); await stepShot(page, 7);                                                       // step 7
    const pdf = await printPdf(page); expect(norm(pdf.text), 'the estimate names Bert as its authorizer').toMatch(/Authorizer\s*BT-S4-2 Bert/); await stepShot(page, 8);   // step 8
  });

  test('10000689 · A new Bill To clears a payer contact as Authorizer but keeps the customer contact @c10000689', async ({ s, page }) => {
    const C = nm('BT-S4-3 Customer'), P = nm('BT-S4-3 Payer'), O = nm('BT-S4-3 Other'); const c = await withContacts(s, C, ['BT-S4-3 Anna']); const p = await withContacts(s, P, ['BT-S4-3 Bert']); await customer(s, O);
    const W = await workOrder(s, c.id, 'BT-S4-3 Unit'); await billTo(s, W.id, p.id);
    await openJob(page, W.id); await pickAu(page, 'BT-S4-3 Bert'); await reload(page);                    // precondition: Bert saved as Authorizer through the screen
    await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                                                                // step 1
    await expect(AU(page)).toContainText('BT-S4-3 Bert'); await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                          // step 2
    await pickBT(page, O); await stepShot(page, 3);                                                                                                                     // steps 3–4
    await expect(BT(page)).toContainText(O); await expect(AU(page)).not.toContainText('BT-S4-3 Bert'); expect(await toasts(page), 'no message about the Authorizer').not.toMatch(/authori[sz]er/i);
    const l = await openAu(page); expect(l).toEqual(['No authorizer', `BT-S4-3 Anna / ${C}`]); await page.keyboard.press('Escape'); await stepShot(page, 5);           // step 5
    await pickAu(page, 'BT-S4-3 Anna'); await expect(AU(page)).toContainText('BT-S4-3 Anna'); await stepShot(page, 6);                                               // step 6
    await pickBT(page, P); await expect(BT(page)).toContainText(P); await expect(AU(page)).toContainText('BT-S4-3 Anna'); await stepShot(page, 7);                   // steps 7–8
    await reload(page); await expect(body(page)).toContainText(C); await stepShot(page, 9);                                                                            // step 9
    await expect(BT(page)).toContainText(P); await expect(AU(page)).toContainText('BT-S4-3 Anna'); await stepShot(page, 10);                                          // step 10
  });

  test('10000690 · Change Customer clears an Authorizer who is a contact of a Bill To that stays @c10000690', async ({ s, page }) => {
    const C = nm('BT-S4-4 Customer'), P = nm('BT-S4-4 Payer'), N = nm('BT-S4-4 New Customer'); const cid = await customer(s, C); await withContacts(s, P, ['BT-S4-4 Bert']);
    const nid = await customer(s, N); await asset(s, nid, 'BT-S4-4 New Unit');
    const W = await workOrder(s, cid, 'BT-S4-4 Unit'); await openJob(page, W.id); await pickBT(page, P); await pickAu(page, 'BT-S4-4 Bert'); await reload(page);   // precondition through the screen
    await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                                                                // step 1
    await expect(AU(page)).toContainText('BT-S4-4 Bert'); await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                          // step 2
    await page.locator(`text=${C}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500); await stepShot(page, 3);   // step 3
    const d = dlg(page); await expect(d).toBeVisible();
    const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(N); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: N }).first().click(); await page.waitForTimeout(2000); await stepShot(page, 4);                  // step 4
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const o = page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S4-4 New Unit' }).first(); if (await o.count()) { await o.click(); await page.waitForTimeout(1500); } else await page.keyboard.press('Escape'); }
    await expect(cf).toContainText(N);
    await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000); await stepShot(page, 5);                                      // step 5
    for (let i = 0; i < 2; i++) { const cfm = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await cfm.count()) { await cfm.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(3000); } }
    await expect(body(page)).toContainText(N); await expect(BT(page)).toContainText(P); await expect(AU(page)).not.toContainText('BT-S4-4 Bert');
  });

  test('10000691 · Authorizer has one line per contact until someone else pays @c10000691', async ({ s, page }) => {
    const S = nm('BT-S4-5 Solo'), P = nm('BT-S4-5 Payer'); const so = await withContacts(s, S, ['BT-S4-5 Anna', 'BT-S4-5 Abe']); await withContacts(s, P, ['BT-S4-5 Bert']);
    const W = await workOrder(s, so.id, 'BT-S4-5 Unit');
    await openJob(page, W.id); await expect(body(page)).toContainText(S); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                                   // step 2
    let l = await openAu(page); expect(l[0]).toBe('No authorizer'); expect(new Set(l.slice(1)), 'one line each, no customer name, no Bert').toEqual(new Set(['BT-S4-5 Anna', 'BT-S4-5 Abe'])); await stepShot(page, 3);   // step 3
    await page.keyboard.press('Escape'); await page.waitForTimeout(800); await expect(page.locator('.q-menu:visible')).toHaveCount(0); await stepShot(page, 4);       // step 4
    await pickBT(page, P); await expect(BT(page)).toContainText(P); await stepShot(page, 5);                                                                          // steps 5–6
    l = await openAu(page); await stepShot(page, 7);                                                                                                                    // step 7
    expect(new Set(l.slice(1, 3))).toEqual(new Set([`BT-S4-5 Anna / ${S}`, `BT-S4-5 Abe / ${S}`])); expect(l[3]).toBe(`BT-S4-5 Bert / ${P}`);
    await page.keyboard.press('Escape');
  });

  test('10000693 · A contact of a customer that is no longer the Bill To is refused as Authorizer @c10000693', async ({ s, page }) => {
    const C = nm('BT-S4-6 Customer'), P = nm('BT-S4-6 Payer'), O = nm('BT-S4-6 Other'); const cid = await customer(s, C); const p = await withContacts(s, P, ['BT-S4-6 Bert']); await customer(s, O);
    const W = await workOrder(s, cid, 'BT-S4-6 Unit'); await billTo(s, W.id, p.id);
    await openJob(page, W.id); const p2 = await page.context().newPage(); await openJob(p2, W.id);                                           // the two tabs
    await page.bringToFront(); await expect(BT(page)).toContainText(P); await expect(AU(page)).not.toContainText('Bert'); await stepShot(page, 1);                   // step 1
    expect(await openAu(page)).toContain(`BT-S4-6 Bert / ${P}`); await stepShot(page, 2);                                                                              // step 2
    await p2.bringToFront(); await expect(body(p2)).toContainText(C); await stepShot(p2, 3);                                                                        // step 3
    await expect(BT(p2)).toContainText(P); await stepShot(p2, 4);                                                                                                    // step 4
    await pickBT(p2, O); await expect(BT(p2)).toContainText(O); await stepShot(p2, 5);                                                                              // steps 5–6
    await page.bringToFront(); await page.waitForTimeout(800); await expect(page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S4-6 Bert' })).toHaveCount(1); await stepShot(page, 7);   // step 7
    await page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S4-6 Bert' }).first().click(); await page.waitForTimeout(3000);
    await expect(AU(page)).not.toContainText('BT-S4-6 Bert'); await stepShot(page, 8);                                                                                 // step 8: refused
    await reload(page); await expect(body(page)).toContainText(C); await stepShot(page, 9);                                                                            // step 9
    await expect(BT(page)).toContainText(O); await expect(AU(page)).not.toContainText('BT-S4-6 Bert'); await stepShot(page, 10);                                      // step 10
    expect((await view(s, W.id)).authorizer_id ?? null, 'nothing saved as Authorizer').toBeFalsy();
    await p2.close();
  });

  test('10000694 · On a phone the Authorizer list shows the payer contacts with its name @c10000694', async ({ s, page }) => {
    const C = nm('BT-S4-7 Customer'), P = nm('BT-S4-7 Payer'); const c = await withContacts(s, C, ['BT-S4-7 Anna']); const p = await withContacts(s, P, ['BT-S4-7 Bert']);
    const W = await workOrder(s, c.id, 'BT-S4-7 Unit'); await billTo(s, W.id, p.id);
    await page.setViewportSize({ width: 390, height: 844 });
    try {
      await openJob(page, W.id); await expect(page.locator('[data-test-id=button_toggle_work_order_details]').first()).toBeVisible(); await stepShot(page, 1);      // step 1: the phone layout
      await page.locator('[data-test-id=button_toggle_work_order_details]').first().click(); await page.waitForTimeout(1500); await stepShot(page, 2);                // step 2
      await BT(page).scrollIntoViewIfNeeded(); await expect(BT(page)).toContainText(P);
      const l = await openAu(page); expect(l).toEqual(['No authorizer', `BT-S4-7 Anna / ${C}`, `BT-S4-7 Bert / ${P}`]); await stepShot(page, 3);                     // step 3
      await page.keyboard.press('Escape');
    } finally { await page.setViewportSize({ width: 1440, height: 900 }); }
  });

  test('10005171 · On a part sale, Authorizer lists the customer then the payer contacts @c10005171', async ({ s, page }) => {
    const C = nm('BT-S4-9 Customer'), P = nm('BT-S4-9 Payer'); const c = await withContacts(s, C, ['BT-S4-9 Anna']); const p = await withContacts(s, P, ['BT-S4-9 Bert']);
    const PS = await partSale(s, c.id); await billTo(s, PS.id, p.id);
    await openJob(page, PS.id, true); await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                             // step 1
    await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                                                                                  // step 2
    const l = await openAu(page); expect(l).toEqual(['No authorizer', `BT-S4-9 Anna / ${C}`, `BT-S4-9 Bert / ${P}`]); await stepShot(page, 3);                       // step 3
    await page.keyboard.press('Escape');
  });

  test('10005172 · A Bill To contact saved as Authorizer prints as the authorizer on the invoice @c10005172', async ({ s, page }) => {
    const C = nm('BT-S4-10 Customer'), P = nm('BT-S4-10 Payer'); const cid = await customer(s, C); const p = await withContacts(s, P, ['BT-S4-10 Bert']);
    const W = await workOrder(s, cid, 'BT-S4-10 Unit'); await billTo(s, W.id, p.id);
    await openJob(page, W.id); await pickAu(page, 'BT-S4-10 Bert');                                       // precondition: Bert picked BEFORE the invoice
    await makeComplete(s, W.id); await invoiceWO(s, W.id); expect((await view(s, W.id)).status, 'precondition: Invoiced').toMatch(/invoiced/i);
    await reload(page); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);                                                                   // step 1
    await expect(AU(page)).toContainText('BT-S4-10 Bert'); await stepShot(page, 2);                                                                                    // step 2 (Bill To on an invoiced job is the locked read-out)
    await expect(body(page)).toContainText(P);
    await openFinance(page, W.id); await expect(body(page)).toContainText(/Invoice/i); await stepShot(page, 3);                                                       // step 3
    const pdf = await printPdf(page); expect(norm(pdf.text), 'the invoice names Bert as its authorizer').toMatch(/Authorizer\s*BT-S4-10 Bert/); await stepShot(page, 4);   // step 4
  });

  test('10001733 · Long and unusual names stay inside the Authorizer list and the deposit toast @c10001733', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const C = nm('BT-S4-8 Northern Plains Heavy Truck and Trailer Repair Services West'); const P = `BT-S4-8 O'Neil & "Fleet" < > NorthernPlainsHeavyTruckandTrailerRepairServicesWest ${nm('').trim()}`;   // run stamp at the end: names must be unique
    const cid = await customer(s, C); const LONG = 'Maximilianbartholomewjohnsonwilliams'; await authorizer(s, cid, LONG, 'BT-S4-8');
    const pid = await customer(s, P); await authorizer(s, pid, 'BT-S4-8', 'Bert');
    const W = await workOrder(s, cid, 'BT-S4-8 Unit'); await billTo(s, W.id, pid); await approve(s, W.id); await deposit(s, W.id, 10);
    await openJob(page, W.id); await expect(body(page)).toContainText(C); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(P); await stepShot(page, 2);                                                                                                  // step 2: characters exactly as typed
    const fit = await BT(page).evaluate((e) => { const card = e.closest('.q-card') as HTMLElement; const r = e.getBoundingClientRect(), c = card.getBoundingClientRect(); return r.right <= c.right + 1; }); expect(fit, 'the name stays inside the card').toBeTruthy();
    const box0 = await AU(page).boundingBox();
    const l = await openAu(page); await stepShot(page, 3);                                                                                                              // step 3
    expect(l).toEqual(['No authorizer', `${LONG} BT-S4-8 / ${C}`, `BT-S4-8 Bert / ${P}`]);
    expect(await page.evaluate(() => window.scrollX), 'the page did not move sideways').toBe(0);
    const over = await page.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => { const m = (e.closest('.q-menu') as HTMLElement).getBoundingClientRect(); return [...e.querySelectorAll('*')].some((c) => { const r = c.getBoundingClientRect(); return r.width && (r.right > m.right + 1 || r.left < m.left - 1); }) || e.scrollWidth > e.clientWidth + 1; }));
    expect(over, 'every row stays inside its row and the list').toEqual([false, false, false]);
    await page.keyboard.press('Escape'); await page.waitForTimeout(800); expect(await AU(page).boundingBox(), 'the card is where it was').toEqual(box0); await stepShot(page, 4);   // step 4
    const bb = (await BT(page).boundingBox())!; await page.mouse.move(bb.x + 30, bb.y + bb.height / 2); await page.waitForTimeout(4000); await stepShot(page, 5);    // step 5
    const tip = page.locator('.q-tooltip:visible, [role=tooltip]:visible').first(); await expect(tip).toContainText('$10.00'); await expect(tip).toContainText(P);
    const tb = (await tip.boundingBox())!; const vw = page.viewportSize()!.width; expect(tb.x >= 0 && tb.x + tb.width <= vw, 'the tooltip stays on screen').toBeTruthy();
    expect(await tip.evaluate((e) => e.scrollWidth <= e.clientWidth + 1 && e.scrollHeight <= e.clientHeight + 1), 'the message stays inside the tooltip').toBeTruthy();
    await page.mouse.move(5, 5); await BT(page).click(); await page.waitForTimeout(2500); await stepShot(page, 6);                                                    // step 6
    const toast = page.locator('.q-notification').filter({ hasText: '$10.00' }).first(); await expect(toast).toContainText(P); await expect(toast.getByRole('button', { name: /Open Deposits/i })).toBeVisible();
    expect(await toast.evaluate((t) => { const r = t.getBoundingClientRect(); return [...t.querySelectorAll('button')].every((b) => { const x = b.getBoundingClientRect(); return x.left >= r.left - 1 && x.right <= r.right + 1 && x.top >= r.top - 1 && x.bottom <= r.bottom + 1; }) && t.scrollWidth <= t.clientWidth + 1; }), 'the message stays in the toast and every button is fully visible').toBeTruthy();
  });
});

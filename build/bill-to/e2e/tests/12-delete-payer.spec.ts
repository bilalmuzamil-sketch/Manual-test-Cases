// 12 · Deleting a customer that pays for others — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10–14 Dec 2026, run62/s12*.mjs) before it was
// automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 12 — the windows' words are quoted
// verbatim from the manual cases.
// Not automated: 10000806 (Skipped in the run).
// TRAPS: a customer can be deleted only with no contacts / work orders / part sales of its own — customer() makes none; the "Pays for" count
// sits beside its label; the payer's own Delete is the last step, so the test checks "found by search" against a control name that IS found.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, contact, workOrder, partSale, billTo, view, call, nm } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, woBillTo, paysFor, counters, bitLine, norm, overflowing } from '../fixtures/ui.js';
import { asUser, go } from '../fixtures/roles.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

const CONFIRM = 'Are you sure you want to delete this company?';
const pays = async (q: Page) => norm(await paysFor(q).locator('xpath=..').innerText());
/** Customer page → edit icon → "Delete" → Confirmation "Delete". Returns the window that follows (Delete Customer / toast / nothing). */
async function startDelete(q: Page, id: string) {
  await openCustomer(q, id); await q.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await q.waitForTimeout(2500);
  const ed = dlg(q); await expect(ed.getByRole('button', { name: /^delete$/i })).toBeVisible();                                                // "Delete" is offered
  const cf = q.locator('.q-dialog:visible').filter({ hasText: CONFIRM }).last();
  // 15 Dec 2026 (v26.50.1-6506083): the first click can land while the window is still settling and open nothing — click again once if so
  for (let i = 0; i < 2 && !(await cf.count()); i++) { await ed.getByRole('button', { name: /^delete$/i }).click(); await q.waitForTimeout(2500); }
  await expect(cf).toBeVisible();                                                                                                                // the Confirmation
  await expect(cf.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(cf.getByRole('button', { name: /^delete$/i })).toBeVisible();
  await cf.getByRole('button', { name: /^delete$/i }).click(); await q.waitForTimeout(2500);
  return q.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ }).last();
}
const exists = async (s: any, name: string) => ((await call(s, '/api/customers?pagination%5BrowsPerPage%5D=10&search=' + encodeURIComponent(name))).j?.data?.collection || []).some((x: any) => x.name === name);

test.describe('12 · Deleting a customer that pays for others', () => {

  test('10000794 · Deleting a customer that is a default opens Delete Customer, and Cancel keeps it @c10000794', async ({ s, page }) => {
    const P = nm('BT-S12-1 Payer'), B = nm('BT-S12-1 Branch'); const p = await customer(s, P); const b = await customer(s, B, p);
    await openCustomer(page, p); expect(await pays(page)).toContain('1'); await stepShot(page, 1);                                                                        // step 1
    const w = await startDelete(page, p); await stepShot(page, 2);                                                                                                        // steps 2–4
    await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`);
    await expect(w.getByRole('link', { name: B })).toBeVisible(); await expect(w.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(w.getByRole('button', { name: /Remove As Default Bill To/i })).toBeVisible();
    await w.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ })).toHaveCount(0); await stepShot(page, 5);   // step 5
    await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); expect(await pays(page)).toContain('1'); await stepShot(page, 6);                 // step 6
    await openCustomer(page, b); await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(P); await stepShot(page, 7);                // step 7
  });

  test('10000795 · Remove As Default Bill To clears both defaults and returns to the Confirmation @c10000795', async ({ s, page }) => {
    const P = nm('BT-S12-2 Payer'), Z = nm('BT-S12-2 Zulu Branch'), A = nm('BT-S12-2 Alpha Branch'); const p = await customer(s, P); const z = await customer(s, Z, p); const a = await customer(s, A, p);   // Zulu made before Alpha
    await openCustomer(page, p); expect(await pays(page)).toContain('2'); await stepShot(page, 1);                                                                        // step 1
    const w = await startDelete(page, p); await stepShot(page, 2);                                                                                                        // steps 2–4
    await expect(w).toContainText(`This customer is the default Bill To for ${A}, ${Z}. Remove it from those customers first.`);
    const links = (await w.getByRole('link').allInnerTexts()).map(norm).filter((t) => t === A || t === Z); expect(links, 'links A to Z').toEqual([A, Z]);
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); await stepShot(page, 5);                                // step 5
    const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/ }).last();
    await expect(r).toContainText(`Remove ${P} as the default Bill To for 2 customers? Open work orders keep their Bill To.`);
    const btns = (await r.locator('button').allInnerTexts()).map(norm).filter(Boolean); expect(btns.indexOf('Cancel')).toBeLessThan(btns.indexOf('Remove'));
    await r.getByRole('button', { name: /^remove$/i }).click(); await page.waitForTimeout(2500); await stepShot(page, 6);                                                 // step 6
    const cf = page.locator('.q-dialog:visible').filter({ hasText: CONFIRM }).last(); await expect(cf).toBeVisible();
    await cf.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible').filter({ hasText: CONFIRM })).toHaveCount(0); await stepShot(page, 7);   // step 7 (Edit Customer stays open behind it)
    await openCustomer(page, p); await expect(counters(page).first()).toBeVisible(); await expect(paysFor(page)).toHaveCount(0); await stepShot(page, 8);               // step 8
    for (const c of [a, z]) { await openCustomer(page, c); await expect(counters(page).first()).toBeVisible(); await expect(bitLine(page)).toHaveCount(0); }   // steps 9–10
  });

  test('10000800 · After Remove As Default Bill To, deleting again removes the payer @c10000800', async ({ s, page }) => {
    const P = nm('BT-S12-3 Payer'), B = nm('BT-S12-3 Branch'); const p = await customer(s, P); const b = await customer(s, B, p);
    await openCustomer(page, p); expect(await pays(page)).toContain('1'); await stepShot(page, 1);                                                                        // step 1
    const w = await startDelete(page, p); await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`); await stepShot(page, 2);   // steps 2–4
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); await stepShot(page, 5);                                // step 5
    const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/ }).last(); await expect(r).toContainText(`Remove ${P} as the default Bill To for 1 customer? Open work orders keep their Bill To.`);
    await r.getByRole('button', { name: /^remove$/i }).click(); await page.waitForTimeout(2500); await stepShot(page, 6);                                                 // step 6
    const cf = page.locator('.q-dialog:visible').filter({ hasText: CONFIRM }).last(); await expect(cf).toBeVisible();
    await cf.getByRole('button', { name: /^delete$/i }).click(); await page.waitForTimeout(3000); await stepShot(page, 7);                                                // step 7
    await expect(page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ })).toHaveCount(0);
    await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3000); await stepShot(page, 8);                                     // step 8
    expect(await exists(s, P), 'step 9: the payer is gone').toBeFalsy(); expect(await exists(s, B), 'step 10: control — the branch is found').toBeTruthy();
    await openCustomer(page, b); await expect(counters(page).first()).toBeVisible(); await expect(bitLine(page)).toHaveCount(0); await stepShot(page, 11);                // step 11
  });

  for (const [id, k, kind] of [['10000802', 'S12-4', 'work order'], ['10000803', 'S12-5', 'part sale']] as const) {
    test(`${id} · A customer that is the Bill To on a ${kind} cannot be deleted @c${id}`, async ({ s, page }) => {
      const P = nm(`BT-${k} Payer`), B = nm(`BT-${k} Branch`); const p = await customer(s, P); const b = await customer(s, B);
      const J = kind === 'work order' ? await workOrder(s, b, `BT-${k} Unit`) : await partSale(s, b); await billTo(s, J.id, p);
      await openCustomer(page, p); await expect(paysFor(page)).toHaveCount(0); await stepShot(page, 1);                                                                   // step 1
      const w = await startDelete(page, p); await stepShot(page, 2);                                                                                                      // steps 2–4
      const t = page.locator('.q-notification:visible').filter({ hasText: 'Company with a work order cannot be deleted.' }).first(); await expect(t).toBeVisible(); await expect(t).toContainText('Please try to resolve this.');
      await expect(w).toHaveCount(0);
      await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); expect(await exists(s, P)).toBeTruthy(); await stepShot(page, 5);               // step 5
    });
  }

  test('10000804 · A payer on a work order gets the work order refusal before Delete Customer @c10000804', async ({ s, page }) => {
    const P = nm('BT-S12-6 Payer'), B = nm('BT-S12-6 Branch'); const p = await customer(s, P); const b = await customer(s, B, p); const J = await workOrder(s, b, 'BT-S12-6 Unit');   // made AFTER the default ⇒ billed to the payer
    let w = await startDelete(page, p); await stepShot(page, 1);                                                                                                          // steps 1–4
    await expect(page.locator('.q-notification:visible').filter({ hasText: 'Company with a work order cannot be deleted.' }).first()).toBeVisible(); await expect(w).toHaveCount(0);
    await openJob(page, J.id); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 5);                                                                   // steps 5–6
    await woBillTo(page).click(); await page.waitForTimeout(1800); await page.locator('.q-menu:visible .q-item').filter({ hasText: `${B} (this customer)` }).first().click(); await page.waitForTimeout(2500);
    await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 7);                                                                               // step 7
    await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 8);                                                           // step 8
    w = await startDelete(page, p); await stepShot(page, 9);                                                                                                              // steps 9–11
    await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`);
  });

  test('10005185 · A payer with a contact gets the contact refusal before Delete Customer @c10005185', async ({ s, page }) => {
    const P = nm('BT-S12-7 Payer'), B = nm('BT-S12-7 Branch'); const p = await customer(s, P); await customer(s, B, p); await contact(s, p, 'BT-S12-7', 'Contact');
    await openCustomer(page, p); expect(await pays(page)).toContain('1'); await stepShot(page, 1);                                                                        // step 1
    // steps 2–4: the existing refusal for contacts IS a greyed-out Delete in Edit Customer with a tooltip (seen by hand 10 Dec, run62/s12c.mjs, and on production)
    await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2500);
    const del = dlg(page).getByRole('button', { name: /^delete$/i }); await expect(del).toBeVisible(); await expect(del).toBeDisabled();
    await del.hover({ force: true }); await expect(page.locator('.q-tooltip:visible, [role=tooltip]:visible').last()).toContainText('Deletion is not possible because this company has related contacts.');
    await expect(page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ })).toHaveCount(0); await page.keyboard.press('Escape'); await page.waitForTimeout(1000);
    let w;
    await openCustomer(page, p); expect(await pays(page)).toContain('1'); await stepShot(page, 5);                                                                        // step 5
    await page.locator('.q-tab').filter({ hasText: /^\s*Contacts/ }).first().click().catch(() => {}); await page.waitForTimeout(2500); await stepShot(page, 6);          // step 6: delete the contact on screen
    await page.locator('main tbody tr:visible').filter({ hasText: /BT-S12-7\s*Contact/ }).first()   /* first and last name are separate cells: textContent has no space between them */.locator('i, button').filter({ hasText: /edit_note/ }).last().click(); await page.waitForTimeout(2500);
    await dlg(page).locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first().click(); await page.waitForTimeout(2000);
    if (await page.locator('.q-dialog:visible').count()) { await dlg(page).locator('button').filter({ hasText: /^\s*(Delete|Yes|Confirm|OK)\s*$/i }).last().click().catch(() => {}); await page.waitForTimeout(3500); }
    await expect(page.locator('main tbody tr:visible').filter({ hasText: /BT-S12-7\s*Contact/ })).toHaveCount(0);
    w = await startDelete(page, p); await stepShot(page, 7);                                                                                                              // steps 7–9
    await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`);
    await w.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); expect(await exists(s, P)).toBeTruthy(); await stepShot(page, 10);      // step 10
  });

  for (const [id, k, order, n] of [['10005910', 'S12-11', ['Delta', 'Bravo', 'Alpha', 'Charlie'], 4], ['10005922', 'S12-12', ['Charlie', 'Alpha', 'Bravo'], 3]] as const) {
    test(`${id} · Delete Customer names ${n === 4 ? 'the first three dependents A to Z and how many more' : 'all three dependents A to Z'} @c${id}`, async ({ s, page }) => {
      const P = nm(`BT-${k} Payer`); const p = await customer(s, P); const N = (x: string) => nm(`BT-${k} ${x} Branch`); const ids: Record<string, string> = {};
      for (const x of order) ids[x] = await customer(s, N(x), p);                                                                                // made out of A to Z order
      await openCustomer(page, p); expect(await pays(page)).toContain(String(n)); await stepShot(page, 1);                                                              // step 1
      const w = await startDelete(page, p); await stepShot(page, 2);                                                                                                    // steps 2–4
      const az = [...order].sort();
      if (n === 4) { await expect(w).toContainText(`This customer is the default Bill To for ${N('Alpha')}, ${N('Bravo')}, ${N('Charlie')} and 1 more. Remove it from those customers first.`); await expect(w).not.toContainText(new RegExp(`for[^.]*${N('Delta').replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`)); }
      else await expect(w).toContainText(`This customer is the default Bill To for ${N('Alpha')}, ${N('Bravo')}, ${N('Charlie')}. Remove it from those customers first.`);
      const links = (await w.getByRole('link').allInnerTexts()).map(norm).filter((t) => az.map(N).includes(t)); expect(links, 'all listed as links, A to Z').toEqual(az.map(N));
      await expect(w.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(w.getByRole('button', { name: /Remove As Default Bill To/i })).toBeVisible();
      if (n === 4) { await w.getByRole('link', { name: N('Delta') }).click(); await page.waitForTimeout(4000); await expect(page.locator('main')).toContainText(N('Delta')); await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(P); }   // step 5
    });
  }

  test('10000805 · Without AP/AR Data, Delete Customer has no Remove As Default Bill To @c10000805', async ({ s }) => {
    const P = nm('BT-S12-8 Payer'), B = nm('BT-S12-8 Branch'); const p = await customer(s, P); await customer(s, B, p);
    await asUser(s, 'noapar', async (q) => {
      await go(q, `/customers/${p}`); await expect(q.locator('main')).toContainText(P);                                                         // step 1
      const w = await startDelete(q, p);                                                                                                         // steps 2–4
      await expect(w).toContainText(`This customer is the default Bill To for ${B}. Remove it from that customer first.`);
      await expect(w.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(w.getByRole('button', { name: /Remove As Default Bill To/i })).toHaveCount(0);
      await w.getByRole('link', { name: B }).click(); await q.waitForTimeout(4000);                                                             // step 5
      await expect(q.locator('main')).toContainText(B); await expect(q.locator('text=Bill Invoices To').first()).toBeVisible(); await expect(q.locator('main')).toContainText(P);
    });
  });
  test('10001739 · Design: Long and special-character names stay inside the Delete Customer windows @c10001739', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const P = `BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, L = nm('BT-S12-10 Northern Plains Heavy Truck and Trailer Repair Services West'), SB = nm('BT-S12-10 Short Branch'), Y = nm('BT-S12-10 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons');
    const p = await customer(s, P); for (const n of [L, SB, Y]) await customer(s, n, p);                                                     // created in this order
    await openCustomer(page, p); expect(await pays(page)).toContain('3'); await stepShot(page, 1);                                                                       // step 1
    const w = await startDelete(page, p); await stepShot(page, 2);                                                                                                       // steps 2–4
    const card = w.locator('.q-card').first(); await expect(w).toContainText(`${Y}, ${L}, ${SB}`);                                               // A to Z, comma separated, symbols as typed
    const links = (await w.getByRole('link').allInnerTexts()).map(norm); expect(links.filter((t) => [Y, L, SB].includes(t))).toEqual([Y, L, SB]);
    expect(await overflowing(w.locator('.q-card').first().locator('xpath=.//*[contains(@class,"q-card__section")]'), card), 'every name stays inside the window').toEqual([]);
    const fully = async (b: any) => { const bb = await b.boundingBox(), cb = await card.boundingBox(); return !!bb && !!cb && bb.x >= cb.x - 1 && bb.x + bb.width <= cb.x + cb.width + 1 && bb.y + bb.height <= cb.y + cb.height + 1; };
    for (const name of [/^cancel$/i, /Remove As Default Bill To/i]) expect(await fully(w.getByRole('button', { name })), `${name} fully visible`).toBeTruthy();
    await w.getByRole('button', { name: /Remove As Default Bill To/i }).click(); await page.waitForTimeout(1500); await stepShot(page, 5);                            // step 5
    const r = page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/i }).last(); const rc = r.locator('.q-card').first();
    await expect(r).toContainText(`Remove ${P} as the default Bill To for 3 customers? Open work orders keep their Bill To.`);
    expect(await overflowing(rc.locator('xpath=.//*[contains(@class,"q-card__section")]'), rc), 'the question stays inside the window').toEqual([]);
    for (const name of [/^remove$/i, /^cancel$/i]) { const b = r.getByRole('button', { name }); const bb = await b.boundingBox(), cb = await rc.boundingBox(); expect(!!bb && !!cb && bb.x + bb.width <= cb.x + cb.width + 1, `${name} fully visible`).toBeTruthy(); }
    await r.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible').filter({ hasText: /as the default Bill To for \d+ customers\?/ })).toHaveCount(0); await stepShot(page, 6);   // step 6 (Delete Customer's own button also reads "Remove As Default Bill To")
    await w.getByRole('button', { name: /^cancel$/i }).click(); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Delete Customer/ })).toHaveCount(0); await stepShot(page, 7);   // step 7
    await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); expect(await pays(page)).toContain('3'); await stepShot(page, 8);                 // step 8
  });
});

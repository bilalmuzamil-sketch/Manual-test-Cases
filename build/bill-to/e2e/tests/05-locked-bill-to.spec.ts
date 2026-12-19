// 05 · Locked Bill To - invoiced and deposits — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9 Dec 2026, run62/s05.mjs, s05r.mjs, seed05.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 5 — the messages are
// quoted verbatim from the manual cases (INV, depositMsg below).
// Not automated: 10005937 and 10005938 ("Staging - …", deposits from two customers through the customer portal) — Skipped in the run; they
// wait for Bill To on Staging.
// TRAPS encoded below:
//  - Read-only Bill To = no drop-down arrow + clicking opens NO list; for a user without Work orders Create & Edit it is plain text, not a <label>.
//  - The tooltip shows only after the pointer RESTS on the field (~5 s); the pointer is moved away first so an old tooltip is not read.
//  - Toasts fade after 10 s: "fades by itself" is measured from the click; "still there after 5 s" likewise.
//  - Deposits are reversed on the HOLDER's customer page, Deposits tab (trash icon) — the work order Finance tab has no reverse control.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, workOrder, partSale, billTo, approve, makeComplete, invoiceWO, deposit, payFull, view, nm } from '../fixtures/api.js';
import { clickCreateInvoice, settleAfterCreateInvoice, openCustomer, openJob, dlg, menuItems, norm, reloadPage } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { asUser, go, type RoleKey } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

const INV = "Invoiced. Reverse the invoice to change who's billed.";
const depositMsg = (kind: 'work order' | 'part sale', amt: string, payer: string) => `This ${kind} has a ${amt} deposit from ${payer}. Reverse it, change the Bill To, then take the deposit again under the new Bill To.`;
const BT = (q: Page) => q.locator('label').filter({ hasText: /^\s*Bill To/ }).or(q.locator('xpath=//*[normalize-space(text())="Bill To"]/parent::*')).first();
const toastLoc = (q: Page) => q.locator('.q-notification:visible').last();
const body = (q: Page) => q.locator('body');
async function readOnly(q: Page) { const t = norm(await BT(q).innerText()); expect(t.includes('arrow_drop_down'), 'read-only: no drop-down arrow').toBeFalsy(); }
async function tip(q: Page) { await q.mouse.move(5, 300); await q.waitForTimeout(600); const bb = (await BT(q).boundingBox())!; await q.mouse.move(bb.x + 30, bb.y + 30); await q.waitForTimeout(5000);
  return norm((await q.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' | ')); }
async function clickBT(q: Page, tap = false) { await q.mouse.move(5, 300); await q.waitForTimeout(500);
  if (tap) { const bb = (await BT(q).boundingBox())!; await q.touchscreen.tap(bb.x + 40, bb.y + bb.height / 2); } else await BT(q).click(); await q.waitForTimeout(1500);
  const t = toastLoc(q); return { at: Date.now(), menu: await q.locator('.q-menu:visible .q-item').count(), text: norm(await t.innerText().catch(() => '')), buttons: (await t.locator('button').allInnerTexts().catch(() => [])).map(norm).filter(Boolean) }; }
async function goneAfter(q: Page, since: number, ms: number) { const w = since + ms - Date.now(); if (w > 0) await q.waitForTimeout(w); return q.locator('.q-notification:visible').count(); }
/** Toast check: message, exact button set, and no customer list. */
function expectToast(c: Awaited<ReturnType<typeof clickBT>>, msg: string, buttons: string[]) {
  expect(c.text).toContain(msg); expect(c.buttons.map((b) => b.replace(/^(close|open_in_new)\s*/i, (m) => m)).sort(), 'the toast buttons').toEqual(buttons.slice().sort()); expect(c.menu, 'no customer list opens').toBe(0);
}
/** A job in a given state (seed05.mjs `job`): customer (+ asset), payer, optionally deposits, Complete, Invoiced, Paid. */
async function job(s: any, k: string, o: { ps?: boolean; state: 'approved' | 'complete' | 'invoiced' | 'paid'; deps?: number[]; depFirst?: boolean; other?: boolean }) {
  const C = nm(`BT-${k} Customer`), P = nm(`BT-${k} Payer`), O = nm(`BT-${k} Other`); const cid = await customer(s, C); const pid = await customer(s, P); if (o.other) await customer(s, O);
  const id = o.ps ? (await partSale(s, cid)).id : (await workOrder(s, cid, `BT-${k} Unit`)).id; await billTo(s, id, pid);
  if (o.state === 'approved') { await approve(s, id); for (const d of o.deps || []) await deposit(s, id, d); }
  if (o.state !== 'approved') { if (o.depFirst) for (const d of o.deps || []) await deposit(s, id, d); await makeComplete(s, id); }
  if (o.state === 'invoiced' || o.state === 'paid') await invoiceWO(s, id); if (o.state === 'paid') await payFull(s, id);
  return { id, C, P, O, pid };
}
const open = (q: Page, id: string, ps = false) => openJob(q, id, ps);
async function pressToast(q: Page, label: string) { await toastLoc(q).locator('button', { hasText: label }).first().click(); await q.waitForTimeout(4500); }

test.describe('05 · Locked Bill To - invoiced and deposits', () => {

  test('10000695 · An invoiced work order Bill To is locked and its toast offers Go To Invoice @c10000695', async ({ s, page }) => {
    const J = await job(s, 'S5-1', { state: 'invoiced' });
    await open(page, J.id); await expect(body(page)).toContainText(J.C); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);               // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(INV); await stepShot(page, 3);                                                                                                   // step 3
    const c = await clickBT(page); expectToast(c, INV, ['Go To Invoice', 'Close']); await stepShot(page, 4);                                                         // step 4
    expect(await goneAfter(page, c.at, 10_700), 'the toast fades by itself after 10 s').toBe(0); await stepShot(page, 5);                                             // step 5
    expectToast(await clickBT(page), INV, ['Go To Invoice', 'Close']); await stepShot(page, 6);                                                                       // step 6
    await pressToast(page, 'Go To Invoice'); await expect(page.locator('.q-tab--active').first()).toContainText('Finance'); await stepShot(page, 7);                // step 7
    const w = await view(s, J.id); expect(w.status).toMatch(/invoiced/i); expect(w.invoice_id).toBeTruthy();
  });

  test('10000697 · After the invoice is reversed the Bill To unlocks and can be changed @c10000697', async ({ s, page }) => {
    const J = await job(s, 'S5-18', { state: 'invoiced', other: true });
    await open(page, J.id); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);                                                             // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(INV); await stepShot(page, 3);                                                                                                   // step 3
    await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await expect(body(page)).toContainText(/Invoice/); await stepShot(page, 4);   // step 4
    const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false; await stepShot(page, 5);                                                // step 5: the invoice's three dots → Reverse
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
    expect(found, 'the invoice menu offers Reverse').toBeTruthy(); const d = dlg(page); await expect(d).toBeVisible();
    await d.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(5000); await stepShot(page, 6);                              // step 6
    expect((await view(s, J.id)).status, 'Complete after the reverse').toMatch(/complete/i); await reloadPage(page); await page.waitForTimeout(5000);
    const c = await clickBT(page); expect(c.text, 'no toast').toBe(''); expect((await menuItems(page))[0]).toBe(`${J.C} (this customer)`); await stepShot(page, 7);  // step 7
    await BT(page).locator('input').fill(J.O); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: J.O }).first().click(); await page.waitForTimeout(2500);
    await expect(BT(page)).toContainText(J.O); await stepShot(page, 8);                                                                                               // step 8
  });

  test('10000698 · An invoiced part sale Bill To is locked and its toast offers Go To Invoice @c10000698', async ({ s, page }) => {
    const J = await job(s, 'S5-2', { ps: true, state: 'invoiced' });
    await open(page, J.id, true); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);                                                       // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(INV); await stepShot(page, 3);                                                                                                   // step 3
    expectToast(await clickBT(page), INV, ['Go To Invoice', 'Close']); await stepShot(page, 4);                                                                       // step 4
    await pressToast(page, 'Go To Invoice'); expect(page.url()).toMatch(/finance/i); expect((await view(s, J.id)).invoice_id).toBeTruthy(); await stepShot(page, 5);   // step 5
  });

  test('10000699 · A Paid work order Bill To is locked like an invoiced one @c10000699', async ({ s, page }) => {
    const J = await job(s, 'S5-3', { state: 'paid' });
    await open(page, J.id); await expect(body(page)).toContainText('Paid'); await stepShot(page, 1);                                                                 // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(INV); await stepShot(page, 3);                                                                                                   // step 3
    expectToast(await clickBT(page), INV, ['Go To Invoice', 'Close']); await stepShot(page, 4);                                                                       // step 4
  });

  test('10000700 · A held deposit locks the Bill To and Open Deposits opens the payer Deposits @c10000700', async ({ s, page }) => {
    const J = await job(s, 'S5-4', { state: 'approved', deps: [10] }); const msg = depositMsg('work order', '$10.00', J.P);
    await open(page, J.id); await expect(body(page)).toContainText(J.C); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    await expect(page.locator('[data-test-id=customer_card_change_action]').first()).toBeEnabled();                    // Change Customer still there and enabled
    expect(await tip(page)).toContain(msg); await stepShot(page, 3);                                                                                                   // step 3
    const c = await clickBT(page); expectToast(c, msg, ['Open Deposits', 'Close']); await stepShot(page, 4);                                                         // step 4
    expect(await goneAfter(page, c.at, 10_700)).toBe(0); await stepShot(page, 5);                                                                                     // step 5
    expectToast(await clickBT(page), msg, ['Open Deposits', 'Close']); await stepShot(page, 6);                                                                       // step 6
    await pressToast(page, 'Open Deposits'); expect(page.url()).toContain(J.pid); await expect(page.locator('main tbody tr').filter({ hasText: '$10.00' }).first()).toBeVisible(); await stepShot(page, 7);   // step 7
  });

  test('10000704 · On a part sale the deposit message says part sale @c10000704', async ({ s, page }) => {
    const J = await job(s, 'S5-7', { ps: true, state: 'approved', deps: [20] }); const msg = depositMsg('part sale', '$20.00', J.P);
    await open(page, J.id, true); await expect(body(page)).toContainText(J.C); await stepShot(page, 1);                                                              // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(msg); await stepShot(page, 3);                                                                                                   // step 3
    expectToast(await clickBT(page), msg, ['Open Deposits', 'Close']); await stepShot(page, 4);                                                                       // step 4
  });

  test('10000705 · Deposit message counts only unreversed deposits, and reversing all unlocks @c10000705', async ({ s, page }) => {
    const J = await job(s, 'S5-5', { state: 'approved', deps: [10, 15.5], other: true });
    await open(page, J.id); await expect(body(page)).toContainText(J.C); await stepShot(page, 1);                                                                     // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    expect(await tip(page)).toContain(`This work order has $25.50 in deposits from ${J.P}. Reverse them, change the Bill To, then take the deposits again under the new Bill To.`); await stepShot(page, 3);   // step 3
    await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 4);                                  // step 4
    await expect(body(page)).toContainText('$10.00'); await expect(body(page)).toContainText('$15.50');
    const rev = async (amt: string) => { await openCustomer(page, J.pid); await page.locator('.q-tab', { hasText: /Deposits/ }).first().click(); await page.waitForTimeout(4000);
      const row = page.locator('main tbody tr').filter({ hasText: amt }).first(); await row.locator('i, button').filter({ hasText: /^delete$/ }).first().click(); await page.waitForTimeout(2000);
      await dlg(page).locator('button').filter({ hasText: /Reverse|Confirm|Yes/ }).last().click(); await page.waitForTimeout(4000);
      await expect(page.locator('main tbody tr').filter({ hasText: amt }).filter({ hasNotText: /revers/i }), `the ${amt} deposit is no longer open`).toHaveCount(0); };
    await rev('$10.00'); await stepShot(page, 5);                                                                                                                       // step 5
    await open(page, J.id); expect(await tip(page)).toContain(depositMsg('work order', '$15.50', J.P)); await stepShot(page, 6);                                       // step 6
    await rev('$15.50'); await stepShot(page, 7);                                                                                                                       // step 7
    await open(page, J.id); const c = await clickBT(page); expect(c.text, 'no toast').toBe(''); expect((await menuItems(page))[0]).toBe(`${J.C} (this customer)`); await stepShot(page, 8);   // step 8
    await BT(page).locator('input').fill(J.O); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: J.O }).first().click(); await page.waitForTimeout(2500);
    await expect(BT(page)).toContainText(J.O); await stepShot(page, 9);                                                                                               // step 9
  });

  for (const [id, kind, field] of [['10000715', 'invoice', 'S5-14'], ['10000716', 'deposit', 'S5-15']] as const) {
    test(`${id} · A Bill To change after ${kind === 'invoice' ? 'invoicing' : 'a deposit'} in another tab is refused and the field locks @c${id}`, async ({ s, page }) => {
      const J = await job(s, field, { state: kind === 'invoice' ? 'complete' : 'approved', other: true });
      const msg = kind === 'invoice' ? INV : depositMsg('work order', '$10.00', J.P); const btns = kind === 'invoice' ? ['Go To Invoice', 'Close'] : ['Open Deposits', 'Close'];
      await open(page, J.id); const p2 = await page.context().newPage(); await open(p2, J.id);
      await page.bringToFront(); await expect(BT(page)).toContainText(J.P); await stepShot(page, 1);                                                                  // step 1
      await p2.bringToFront(); await expect(body(p2)).toContainText(J.C); await stepShot(p2, 2);                                                                    // step 2
      await p2.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await p2.waitForTimeout(4000); await stepShot(p2, 3);                                     // step 3
      if (kind === 'invoice') { await clickCreateInvoice(p2); expect((await view(s, J.id)).status).toMatch(/invoiced/i); }   // step 4
      else { await p2.locator('button:visible', { hasText: 'Add Deposit' }).first().click(); await p2.waitForTimeout(2500); const d = dlg(p2); await stepShot(p2, 4);                                                              // steps 4–7
        const pm = d.locator('label').filter({ hasText: /Payment Method/ }).first(); await pm.click(); await p2.waitForTimeout(1200); await p2.locator('.q-menu:visible .q-item').first().click(); await p2.waitForTimeout(800);
        const am = d.locator('label').filter({ hasText: /Deposit Amount/ }).locator('input').first(); await am.fill('10.00'); await expect(am).toHaveValue('10.00');
        await d.locator('button', { hasText: /Record Deposit|Submit Deposit/ }).first().click(); await p2.waitForTimeout(5000); await expect(body(p2)).toContainText('$10.00'); }
      await page.bringToFront(); await expect(BT(page)).toContainText(J.P); await stepShot(page, 5);                                                                  // step 5 / 8: as it was
      await BT(page).click(); await page.waitForTimeout(2000); expect((await menuItems(page)).length, 'the list opens (tab not refreshed)').toBeGreaterThan(0); await stepShot(page, 6);   // step 6 / 9
      await BT(page).locator('input').fill(J.O); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: J.O }).first().click(); await page.waitForTimeout(3000); await stepShot(page, 7);   // step 7 / 10
      const t = toastLoc(page); await expect(t).toContainText(msg); for (const b of btns) await expect(t.getByRole('button', { name: b })).toBeVisible();
      await expect(BT(page)).toContainText(J.P); expect((await view(s, J.id)).bill_to_company_name, 'the change was refused').toBe(J.P);
      expect(await tip(page)).toContain(msg); await stepShot(page, 8);                                                                                                 // step 8 / 11
      await p2.close();
    });
  }

  test('10000717 · An invoiced work order that also holds a deposit shows the Invoiced message @c10000717', async ({ s, page }) => {
    const J = await job(s, 'S5-16', { state: 'invoiced', deps: [10], depFirst: true });
    await open(page, J.id); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);                                                             // step 1
    await expect(BT(page)).toContainText(J.P); await readOnly(page); await stepShot(page, 2);                                                                         // step 2
    const t = await tip(page); expect(t).toContain(INV); expect(t).not.toContain('deposit from'); await stepShot(page, 3);                                           // step 3
    expectToast(await clickBT(page), INV, ['Go To Invoice', 'Close']); await stepShot(page, 4);                                                                       // step 4 (no Open Deposits)
  });

  test('10005317 · An invoiced self-billed work order has no Change Customer; after Reverse it moves and bills the new customer @c10005317', async ({ s, page }) => {
    const OLD = nm('BT-S5-21 Old'), NEW = nm('BT-S5-21 New'); const o = await customer(s, OLD); const n = await customer(s, NEW); await asset(s, n, 'BT-S5-21 New Unit');
    const W = await workOrder(s, o, 'BT-S5-21 Old Unit'); await makeComplete(s, W.id); await invoiceWO(s, W.id);
    await open(page, W.id); await expect(body(page)).toContainText(OLD); await expect(body(page)).toContainText('Invoiced'); await stepShot(page, 1);               // step 1
    await expect(BT(page)).toContainText(/This customer/i); await readOnly(page); await stepShot(page, 2);                                                            // step 2
    await page.locator(`text=${OLD}`).first().hover(); await page.waitForTimeout(800);
    await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);
    expect(await tip(page)).toContain(INV); await stepShot(page, 3);                                                                                                   // step 3
    // 19 Dec 2026 (proof headed3-05): the Finance tab answered "This section could not load"; the guard reloaded the page and the Reverse menu was
    // looked for while the page was still on its spinner. Wait for the invoice itself (60 s) before opening the menu.
    await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await expect(page.locator('main').getByText(/Invoice:/).first()).toBeVisible({ timeout: 60_000 }); await page.waitForTimeout(1500); await stepShot(page, 4);   // steps 4–5
    const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); for (let i = 0; i < await kb.count(); i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); break; } await page.keyboard.press('Escape'); }
    await dlg(page).locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(5000); expect((await view(s, W.id)).status).toMatch(/complete/i);
    await reloadPage(page); await page.waitForTimeout(5000);
    await page.locator(`text=${OLD}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500); await stepShot(page, 6);   // step 6
    const d = dlg(page); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(NEW); await page.waitForTimeout(2500); await stepShot(page, 7);   // step 7
    await page.locator('.q-menu:visible .q-item').filter({ hasText: NEW }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S5-21 New Unit' }).first(); if (await op.count()) await op.click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(1200); }
    await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000);
    for (let i = 0; i < 2; i++) { const cfm = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await cfm.count()) { await cfm.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(3000); } }
    await expect(body(page)).toContainText(NEW); await expect(BT(page)).toContainText(/This customer/i);
    const num0 = (await view(s, W.id)).display_number;
    await openFinance(page, W.id); await clickCreateInvoice(page); await stepShot(page, 8);   // step 8
    await settleAfterCreateInvoice(page);   // Create Invoice pops "New Customer Payment"
    const w = await view(s, W.id); expect(w.status).toMatch(/invoiced/i); expect(w.display_number, 'the same invoice number as the reversed one').toBe(num0);
    const pdf = await printPdf(page); const t = norm(pdf.text); await stepShot(page, 9);                                                                               // step 9
    expect(t).toContain(`INV-${num0}`); expect(t).toMatch(new RegExp('BILL TO.*' + NEW.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))); expect(pdf.items.some((i: any) => i.page === 1 && /^customer$/i.test(i.str.trim())), 'no Customer block heading (it bills itself)').toBeFalsy(); expect(t).not.toContain(OLD);
  });

  // ---- restricted roles (fixtures/roles.ts). Records are made by the Admin BEFORE switching. ----
  const roleCases: [string, RoleKey, string, 'invoiced' | 'deposit', string[], { phone?: boolean; fade?: boolean }][] = [
    ['10000713', 'nojobedit', 'S5-12', 'invoiced', ['Close'], {}],
    ['10000714', 'nojobedit', 'S5-13', 'deposit', ['Close'], {}],
    ['10000718', 'noapar', 'S5-17', 'deposit', ['Close'], { phone: true }],
    ['10000709', 'nosfd', 'S5-8', 'invoiced', ['Close'], {}],
    ['10000710', 'noinvview', 'S5-9', 'invoiced', ['Close'], {}],
    ['10000711', 'noapar', 'S5-10', 'deposit', ['Close'], { fade: true }],
    ['10000712', 'nocustview', 'S5-11', 'deposit', ['Close'], {}],
    ['10005315', 'nosfd', 'S5-19', 'invoiced', ['Close'], {}],
    ['10005316', 'noaparcust', 'S5-20', 'deposit', ['Close'], {}],
  ];
  for (const [id, who, k, kind, btns, opt] of roleCases) {
    test(`${id} · As a user without the right (${who}) the ${kind === 'invoiced' ? 'Invoiced' : 'deposit'} toast shows only Close @c${id}`, async ({ s }) => {
      const J = await job(s, k, kind === 'invoiced' ? { state: 'invoiced' } : { state: 'approved', deps: [10] });
      const msg = kind === 'invoiced' ? INV : depositMsg('work order', '$10.00', J.P);
      await asUser(s, who, async (q) => {
        await go(q, `/workorders/${J.id}`);                                                                                                   // step 1
        // laid-out text (innerText), polled: without Customers View the card is drawn differently (10000712 / 10005316 first run) — print it if the name is missing
        const want = kind === 'invoiced' ? 'Invoiced' : J.C; const seen = (t: string) => t.includes(want) || (kind !== 'invoiced' && t.includes(J.C.split(' ').slice(0, 2).join(' ') + ' ..'));   // this layout shortens the name to "<start> .." (15 Dec)
        let txt = ''; for (let i = 0; i < 10 && !seen(txt); i++) { txt = norm(await body(q).innerText()); if (!seen(txt)) await q.waitForTimeout(2000); }
        if (!seen(txt)) console.log(`${id} step 1 page text:`, txt.slice(0, 900)); expect(seen(txt), `the work order opens for ${want}`).toBeTruthy();
        if (opt.phone) { await expect(q.locator('[data-test-id=button_toggle_work_order_details]').first()).toBeVisible(); await q.locator('[data-test-id=button_toggle_work_order_details]').first().click(); await q.waitForTimeout(1500); await BT(q).scrollIntoViewIfNeeded(); }
        await expect(BT(q)).toContainText(J.P);                                                                                               // step 2
        const c = await clickBT(q, !!opt.phone); expectToast(c, msg, btns);                                                                   // step 3
        if (opt.fade) { expect(await goneAfter(q, c.at, 5_000), 'still showing 5 s after it appeared').toBeGreaterThan(0); expect(await goneAfter(q, c.at, 10_700), 'faded by itself').toBe(0); }   // steps 4–5
      }, { phone: opt.phone });
    });
  }
});

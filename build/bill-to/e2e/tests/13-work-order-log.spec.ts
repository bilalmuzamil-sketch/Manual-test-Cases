// 13 · Work Order Log — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–10 Dec 2026, run62/s13a.mjs, s13l.mjs) before it
// was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 13 — quoted in the manual case.
// A log row reads "Bill To changed  <user>  -  Bill To: <from> → <to>  <date>"; the names are links (<a>) when the user may open customers.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, workOrder, partSale, billTo, view, makeComplete, invoiceWO, nm } from '../fixtures/api.js';
import { openJob, dlg, menuItems, woBillTo, norm, settleAfterCreateInvoice, reloadPage, closeNewLine } from '../fixtures/ui.js';
import { openFinance, printPdf, blockOf } from '../fixtures/pdf.js';
import { asUser, go } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

async function openLog(q: Page) {   // the page has several ⋮ menus (and a restricted user's page lays them out differently): open each until one offers Audit Log
  // a work order with no lines opens "New Line" by itself (15 Dec 2026) and it covers the ⋮ menus — close it first.
  // 18 Dec 2026 (hand-over proof h3-13, Staging median ~1 s): on a slow site the window opens AFTER a one-time check and covers the menus,
  // so it is waited for (up to 4 s), closed before every ⋮ click, and the round is tried twice.
  const nl = q.locator('.q-dialog:visible').filter({ hasText: 'New Line' });
  // closeNL(0) only LOOKS — in Playwright a waitFor timeout of 0 means "wait for ever", which hung every test in headed-13 (18 Dec 08:26).
  const closeNL = async (wait: number) => { if (wait > 0) await nl.first().waitFor({ state: 'visible', timeout: wait }).catch(() => {}); if (await nl.count()) await closeNewLine(nl.first()); };
  await closeNL(4000);
  const dots = q.locator('i:visible').filter({ hasText: /^more_vert$/ }); let ok = false;
  for (let round = 0; round < 2 && !ok; round++) {
    if (round) { console.log('openLog: no menu offered Audit Log — closing any window and trying again'); await q.keyboard.press('Escape').catch(() => {}); await closeNL(3000); }
    const n = await dots.count();
    for (let i = 0; i < n && !ok; i++) { await closeNL(0); await dots.nth(i).click().catch(() => {}); await q.waitForTimeout(1200); const it = q.locator('.q-menu:visible .q-item').filter({ hasText: /Audit Log/ }).first(); if (await it.count()) { await it.click(); ok = true; } else { await q.keyboard.press('Escape'); await q.waitForTimeout(400); } }
  }
  expect(ok, 'a menu offers Audit Log').toBeTruthy(); await q.waitForTimeout(3500); return dlg(q); }
const logRows = (d: ReturnType<typeof dlg>) => d.locator('tbody tr').evaluateAll((es) => es.map((e) => ({ t: (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim(), links: [...e.querySelectorAll('a')].map((a) => (a as HTMLElement).innerText.trim()) })).filter((r) => r.t));
async function pickBT(q: Page, name: string) { await woBillTo(q).click(); await q.waitForTimeout(1800); const first = (await menuItems(q))[0]; await woBillTo(q).locator('input').fill(name); await q.waitForTimeout(2500); await q.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await q.waitForTimeout(2500); return first; }
async function changeCustomer(q: Page, oldName: string, newName: string) {
  await q.locator(`text=${oldName}`).first().hover(); await q.waitForTimeout(800); await q.locator('[data-test-id=customer_card_change_action]').first().click(); await q.waitForTimeout(2500);
  const d = dlg(q); await expect(d).toBeVisible(); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await q.waitForTimeout(1500); await cf.locator('input').fill(newName); await q.waitForTimeout(2500);
  await q.locator('.q-menu:visible .q-item').filter({ hasText: newName }).first().click(); await q.waitForTimeout(2000); await expect(cf).toContainText(newName);
  const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await q.waitForTimeout(2000); const o = q.locator('.q-menu:visible .q-item').first(); if (await o.count()) await o.click(); await q.waitForTimeout(1200); }
  await d.getByRole('button', { name: /update customer/i }).click(); await q.waitForTimeout(4000);
  for (let i = 0; i < 2; i++) { const cfm = q.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await cfm.count()) { await cfm.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await q.waitForTimeout(3000); } }
}
const btEntry = (from: string, to: string) => (r: { t: string }) => r.t.startsWith('Bill To changed') && r.t.includes(`Bill To: ${from} → ${to}`);

test.describe('13 · Work Order Log', () => {

  for (const [id, k, ps] of [['10000807', 'S13-1', false], ['10000809', 'S13-2', true]] as const) {
    test(`${id} · Changing a ${ps ? 'part sale' : 'work order'} Bill To adds a Bill To changed entry with both links @c${id}`, async ({ s, page }) => {
      const B = nm(`BT-${k} Branch`), P = nm(`BT-${k} Payer`); const b = await customer(s, B); const p = await customer(s, P);
      const J = ps ? await partSale(s, b) : await workOrder(s, b, `BT-${k} Unit`);
      await openJob(page, J.id, ps); await expect(page.locator('body')).toContainText(B); await stepShot(page, 1);                                                    // step 1
      await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                          // step 2
      expect(await pickBT(page, P)).toBe(`${B} (this customer)`); await stepShot(page, 3);                                                                            // step 3
      await expect(woBillTo(page)).toContainText(P); await stepShot(page, 4);                                                                                         // step 4
      const d = await openLog(page); const rows = await logRows(d); await stepShot(page, 5);                                                                          // step 5
      expect(btEntry(B, P)(rows[0]), 'the newest entry is "Bill To changed" from the branch to the payer').toBeTruthy(); expect(rows[0].links).toEqual([B, P]);
      // the header row can sit in tbody too, so the entry row is found by its text
      if (!ps) { const a = d.locator('tbody tr').filter({ hasText: 'Bill To changed' }).first().locator('a').filter({ hasText: P }).first(); const pop = page.context().waitForEvent('page', { timeout: 6000 }).catch(() => null); await a.click({ force: true }); const np = await pop;   // a link may open a new tab
        const q = np || page; await q.waitForLoadState().catch(() => {}); await q.waitForTimeout(4000); expect(q.url()).toContain(p); await expect(q.locator('main')).toContainText(P); if (np) await np.close(); }   // step 6
    });
  }

  test('10000810 · Change Customer that moves the Bill To to the new default adds a log entry @c10000810', async ({ s, page }) => {
    const B1 = nm('BT-S13-3 Branch One'), P1 = nm('BT-S13-3 Payer One'), B2 = nm('BT-S13-3 Branch Two'), P2 = nm('BT-S13-3 Payer Two');
    const b1 = await customer(s, B1, await customer(s, P1)); const b2 = await customer(s, B2, await customer(s, P2)); await asset(s, b2, 'BT-S13-3 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-3 Unit');
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(B1); await stepShot(page, 1);                                                         // step 1
    await expect(woBillTo(page)).toContainText(P1); await stepShot(page, 2);                                                                                          // step 2
    await changeCustomer(page, B1, B2); await stepShot(page, 3);                                                                                                       // steps 3–4
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(P2); await stepShot(page, 5);                                   // step 5
    const rows = await logRows(await openLog(page)); await stepShot(page, 6);                                                                                          // step 6
    expect(rows.some((r) => r.t.includes(`Customer: ${B1} → ${B2}`)), 'the customer change entry').toBeTruthy();
    const e = rows.find(btEntry(P1, P2)); expect(e, '"Bill To changed" from Payer One to Payer Two').toBeTruthy(); expect(e!.links).toEqual([P1, P2]);
  });

  test('10000811 · Plain Change Customer on a self-billed work order logs only the customer change @c10000811', async ({ s, page }) => {
    const B1 = nm('BT-S13-4 Branch One'), B2 = nm('BT-S13-4 Branch Two'); const b1 = await customer(s, B1); const b2 = await customer(s, B2); await asset(s, b2, 'BT-S13-4 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-4 Unit');
    await openJob(page, W.id); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 1);                                                 // steps 1–2
    await changeCustomer(page, B1, B2); await stepShot(page, 3);                                                                                                       // steps 3–4
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 5);                     // step 5
    const rows = await logRows(await openLog(page)); await stepShot(page, 6);                                                                                          // step 6
    expect(rows[0].t, 'the newest entry is the customer change').toContain(`Customer: ${B1} → ${B2}`); expect(rows.filter((r) => r.t.startsWith('Bill To changed')), 'no Bill To changed entry').toEqual([]);
  });

  test('10005186 · Change Customer to a customer with a default adds a Bill To changed entry @c10005186', async ({ s, page }) => {
    const B1 = nm('BT-S13-7 Branch One'), B2 = nm('BT-S13-7 Branch Two'), P = nm('BT-S13-7 Payer'); const b1 = await customer(s, B1); const b2 = await customer(s, B2, await customer(s, P)); await asset(s, b2, 'BT-S13-7 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-7 Unit');
    await openJob(page, W.id); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 1);                                                 // steps 1–2
    await changeCustomer(page, B1, B2); await stepShot(page, 3);                                                                                                       // steps 3–5
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(P);
    const rows = await logRows(await openLog(page)); await stepShot(page, 6);                                                                                          // step 6
    expect(rows.some((r) => r.t.includes(`Customer: ${B1} → ${B2}`))).toBeTruthy();
    const e = rows.find(btEntry(B1, P)); expect(e, '"Bill To changed" from Branch One to the payer').toBeTruthy(); expect(e!.links).toEqual([B1, P]);
  });

  test('10000812 · Without Customers View the Bill To changed entry shows the names without links @c10000812', async ({ s }) => {
    const B = nm('BT-S13-5 Branch'), P = nm('BT-S13-5 Payer'); const b = await customer(s, B); const p = await customer(s, P); const W = await workOrder(s, b, 'BT-S13-5 Unit'); await billTo(s, W.id, p);   // changed by the Admin
    await asUser(s, 'nocustview', async (q) => {
      await openJob(q, W.id); await expect(q.locator('body')).toContainText(W.number);   // step 1 — openJob closes the empty job's New Line window (L0925 add. 14)
      const rows = await logRows(await openLog(q)); const e = rows.find(btEntry(B, P));                                                      // step 2
      expect(e, 'the Bill To changed entry with both names').toBeTruthy(); expect(e!.links, 'neither name is a link').toEqual([]);
    });
    void view;
  });
  test('10005342 · Picking the current Bill To again adds no Bill To changed entry @c10005342', async ({ s, page }) => {
    const B = nm('BT-S13-8 Branch'), P = nm('BT-S13-8 Payer'); const b = await customer(s, B); const p = await customer(s, P); const J = await workOrder(s, b, 'BT-S13-8 Unit');
    await openJob(page, J.id); await pickBT(page, P);                                                                                          // precondition: one change, made on screen
    await openJob(page, J.id); await expect(page.locator('body')).toContainText(B); await stepShot(page, 1);                                                           // step 1
    await expect(woBillTo(page)).toContainText(P); await stepShot(page, 2);                                                                                              // step 2
    await woBillTo(page).click(); await page.waitForTimeout(1800); await woBillTo(page).locator('input').fill(P); await page.waitForTimeout(2500);
    expect((await menuItems(page)).some((t) => t.includes(P)), 'the payer is in the list').toBeTruthy(); await stepShot(page, 3);                                       // step 3
    await page.locator('.q-menu:visible .q-item').filter({ hasText: P }).first().click(); await page.waitForTimeout(2500); await expect(woBillTo(page)).toContainText(P); await stepShot(page, 4);   // step 4
    const d = await openLog(page); const rows = await logRows(d); const bt = rows.filter((r) => r.t.startsWith('Bill To changed')); await stepShot(page, 5);            // step 5
    expect(bt, 'exactly one Bill To changed entry').toHaveLength(1); expect(bt[0].t).toContain(`Bill To: ${B} → ${P}`);
  });

  test('10005343 · Invoiced bill-to work order: after Reverse, Change Customer logs its Bill To change @c10005343', async ({ s, page }) => {
    const P1 = nm('BT-S13-9 Payer One'), P2 = nm('BT-S13-9 Payer Two'), B1 = nm('BT-S13-9 Branch One'), B2 = nm('BT-S13-9 Branch Two');
    const p1 = await customer(s, P1); const p2 = await customer(s, P2); const b1 = await customer(s, B1, p1); const b2 = await customer(s, B2, p2); await asset(s, b2, 'BT-S13-9 Unit Two');
    const W = await workOrder(s, b1, 'BT-S13-9 Unit'); await makeComplete(s, W.id); await invoiceWO(s, W.id); const number = (await view(s, W.id)).display_number;
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(B1); await expect(page.locator('body')).toContainText(/Invoiced/); await stepShot(page, 1);   // step 1
    await expect(woBillTo(page)).toContainText(P1); expect(norm(await woBillTo(page).innerText())).not.toContain('arrow_drop_down'); await stepShot(page, 2);           // step 2: locked
    await page.locator(`text=${B1}`).first().hover(); await page.waitForTimeout(800); await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);
    await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 3);                                     // step 3
    const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
    expect(found, 'the invoice menu offers Reverse').toBeTruthy(); const cd = dlg(page); await expect(cd).toBeVisible();
    await cd.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(5000); await reloadPage(page); await page.waitForTimeout(5000); await stepShot(page, 4);   // step 4
    expect((await view(s, W.id)).status).toMatch(/complete/i); await expect(woBillTo(page)).toContainText(P1); expect(norm(await woBillTo(page).innerText())).toContain('arrow_drop_down');
    await changeCustomer(page, B1, B2); await openJob(page, W.id); await stepShot(page, 5);                                                                             // steps 5–6
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(P2);
    await openFinance(page, W.id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); await stepShot(page, 7);   // step 7
    expect((await view(s, W.id)).status).toMatch(/invoiced/i); expect((await view(s, W.id)).display_number, 'same invoice number').toBe(number);
    await openFinance(page, W.id); const { items } = await printPdf(page); expect(blockOf(items, 'b')).toContain(P2); expect(blockOf(items, 'c')).toContain(B2); await stepShot(page, 8);   // step 8
    await openJob(page, W.id); const d = await openLog(page); const rows = await logRows(d); await stepShot(page, 9);                                                  // step 9
    expect(rows.some((r) => r.t.includes(`Customer: ${B1} → ${B2}`)), 'the customer change entry').toBeTruthy();
    const e = rows.find(btEntry(P1, P2)); expect(e, 'Bill To changed from Payer One to Payer Two').toBeTruthy(); expect(e!.links).toEqual(expect.arrayContaining([P1, P2]));
  });

  test('10001741 · Long and unusual customer names stay inside the Work Order Log Details cell @c10001741', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const L = nm('BT-S13-6 Northern Plains Heavy Truck and Trailer Repair Services West'), N = `BT-S13-6NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, Y = nm('BT-S13-6 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons');
    const l = await customer(s, L); await customer(s, N); await customer(s, Y); const W = await workOrder(s, l, 'BT-S13-6 Unit');
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(L); await stepShot(page, 1);                                                           // step 1
    await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 2);                                                                             // step 2
    await pickBT(page, N); await expect(woBillTo(page)).toContainText(N); await stepShot(page, 3);                                                                     // steps 3–4
    const card = page.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]');
    const inside = async (inner: any, outer: any) => { const a = await inner.boundingBox(), b = await outer.boundingBox(); return !!a && !!b && a.x >= b.x - 1 && a.x + a.width <= b.x + b.width + 1; };
    expect(await inside(woBillTo(page), card), 'the Bill To field stays inside the card').toBeTruthy();
    await pickBT(page, Y); await expect(woBillTo(page)).toContainText(Y); await stepShot(page, 5);                                                                     // steps 5–6
    const d = await openLog(page); const rows = await logRows(d); await stepShot(page, 7);                                                                              // step 7
    const bt = rows.filter((r) => r.t.startsWith('Bill To changed')); expect(bt.length).toBeGreaterThanOrEqual(2);
    expect(bt[0].t).toContain(`Bill To: ${N} → ${Y}`); expect(bt[1].t).toContain(`Bill To: ${L} → ${N}`); expect(bt[0].links).toEqual(expect.arrayContaining([N, Y]));
    const spill = await d.locator('tbody tr').filter({ hasText: 'Bill To changed' }).evaluateAll((trs) => trs.slice(0, 2).flatMap((tr) => [...tr.querySelectorAll('td')].flatMap((td) => {
      const c = td.getBoundingClientRect(); return [...td.querySelectorAll('a, span, div')].map((el) => { const r = el.getBoundingClientRect(); return (r.width && (r.right > c.right + 1 || r.bottom > c.bottom + 1)) ? (el as HTMLElement).innerText.slice(0, 40) : null; }).filter(Boolean); })));
    expect(spill, 'every name stays inside its own Details cell').toEqual([]);
  });
});

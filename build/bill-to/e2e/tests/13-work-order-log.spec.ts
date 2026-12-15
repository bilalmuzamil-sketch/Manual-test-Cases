// 13 · Work Order Log — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–10 Dec 2026, run62/s13a.mjs, s13l.mjs) before it
// was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 13 — quoted in the manual case.
// A log row reads "Bill To changed  <user>  -  Bill To: <from> → <to>  <date>"; the names are links (<a>) when the user may open customers.
// Not automated: 10001741 (layout picture check, still to write).
import { test, expect } from '../fixtures/test.js';
import { customer, asset, workOrder, partSale, billTo, view, nm } from '../fixtures/api.js';
import { openJob, dlg, menuItems, woBillTo, norm } from '../fixtures/ui.js';
import { asUser, go } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

async function openLog(q: Page) { await q.locator('main i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await q.waitForTimeout(1200); await q.locator('.q-menu:visible .q-item').filter({ hasText: /Audit Log|Log/ }).first().click(); await q.waitForTimeout(4000); return dlg(q); }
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
      await openJob(page, J.id, ps); await expect(page.locator('body')).toContainText(B);                                                    // step 1
      await expect(woBillTo(page)).toContainText(/This customer/i);                                                                          // step 2
      expect(await pickBT(page, P)).toBe(`${B} (this customer)`);                                                                            // step 3
      await expect(woBillTo(page)).toContainText(P);                                                                                         // step 4
      const d = await openLog(page); const rows = await logRows(d);                                                                          // step 5
      expect(btEntry(B, P)(rows[0]), 'the newest entry is "Bill To changed" from the branch to the payer').toBeTruthy(); expect(rows[0].links).toEqual([B, P]);
      if (!ps) { await d.locator('tbody tr').first().locator('a').filter({ hasText: P }).first().click(); await page.waitForTimeout(4000); expect(page.url()).toContain(p); await expect(page.locator('main')).toContainText(P); }   // step 6
    });
  }

  test('10000810 · Change Customer that moves the Bill To to the new default adds a log entry @c10000810', async ({ s, page }) => {
    const B1 = nm('BT-S13-3 Branch One'), P1 = nm('BT-S13-3 Payer One'), B2 = nm('BT-S13-3 Branch Two'), P2 = nm('BT-S13-3 Payer Two');
    const b1 = await customer(s, B1, await customer(s, P1)); const b2 = await customer(s, B2, await customer(s, P2)); await asset(s, b2, 'BT-S13-3 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-3 Unit');
    await openJob(page, W.id); await expect(page.locator('body')).toContainText(B1);                                                         // step 1
    await expect(woBillTo(page)).toContainText(P1);                                                                                          // step 2
    await changeCustomer(page, B1, B2);                                                                                                       // steps 3–4
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(P2);                                   // step 5
    const rows = await logRows(await openLog(page));                                                                                          // step 6
    expect(rows.some((r) => r.t.includes(`Customer: ${B1} → ${B2}`)), 'the customer change entry').toBeTruthy();
    const e = rows.find(btEntry(P1, P2)); expect(e, '"Bill To changed" from Payer One to Payer Two').toBeTruthy(); expect(e!.links).toEqual([P1, P2]);
  });

  test('10000811 · Plain Change Customer on a self-billed work order logs only the customer change @c10000811', async ({ s, page }) => {
    const B1 = nm('BT-S13-4 Branch One'), B2 = nm('BT-S13-4 Branch Two'); const b1 = await customer(s, B1); const b2 = await customer(s, B2); await asset(s, b2, 'BT-S13-4 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-4 Unit');
    await openJob(page, W.id); await expect(woBillTo(page)).toContainText(/This customer/i);                                                 // steps 1–2
    await changeCustomer(page, B1, B2);                                                                                                       // steps 3–4
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(/This customer/i);                     // step 5
    const rows = await logRows(await openLog(page));                                                                                          // step 6
    expect(rows[0].t, 'the newest entry is the customer change').toContain(`Customer: ${B1} → ${B2}`); expect(rows.filter((r) => r.t.startsWith('Bill To changed')), 'no Bill To changed entry').toEqual([]);
  });

  test('10005186 · Change Customer to a customer with a default adds a Bill To changed entry @c10005186', async ({ s, page }) => {
    const B1 = nm('BT-S13-7 Branch One'), B2 = nm('BT-S13-7 Branch Two'), P = nm('BT-S13-7 Payer'); const b1 = await customer(s, B1); const b2 = await customer(s, B2, await customer(s, P)); await asset(s, b2, 'BT-S13-7 Two Unit');
    const W = await workOrder(s, b1, 'BT-S13-7 Unit');
    await openJob(page, W.id); await expect(woBillTo(page)).toContainText(/This customer/i);                                                 // steps 1–2
    await changeCustomer(page, B1, B2);                                                                                                       // steps 3–5
    await expect(page.locator('body')).toContainText(B2); await expect(woBillTo(page)).toContainText(P);
    const rows = await logRows(await openLog(page));                                                                                          // step 6
    expect(rows.some((r) => r.t.includes(`Customer: ${B1} → ${B2}`))).toBeTruthy();
    const e = rows.find(btEntry(B1, P)); expect(e, '"Bill To changed" from Branch One to the payer').toBeTruthy(); expect(e!.links).toEqual([B1, P]);
  });

  test('10000812 · Without Customers View the Bill To changed entry shows the names without links @c10000812', async ({ s }) => {
    const B = nm('BT-S13-5 Branch'), P = nm('BT-S13-5 Payer'); const b = await customer(s, B); const p = await customer(s, P); const W = await workOrder(s, b, 'BT-S13-5 Unit'); await billTo(s, W.id, p);   // changed by the Admin
    await asUser(s, 'nocustview', async (q) => {
      await go(q, `/workorders/${W.id}`); await expect(q.locator('body')).toContainText(W.number);                                           // step 1
      const rows = await logRows(await openLog(q)); const e = rows.find(btEntry(B, P));                                                      // step 2
      expect(e, 'the Bill To changed entry with both names').toBeTruthy(); expect(e!.links, 'neither name is a link').toEqual([]);
    });
    void view;
  });
});

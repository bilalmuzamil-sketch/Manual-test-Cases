// 16 · QuickBooks sync — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Passed by hand on qb1 (10 Dec 2026, run62/s16n.mjs) before it was automated (Rule 115).
// Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 17 (QuickBooks follows the Bill To) — quoted in the manual case.
//
// ONLY 10000845 is automated. The other QuickBooks cases are MANUAL (README → "Not automated"): every one either reads the QuickBooks sandbox
// company itself (needs an Intuit sign-in, which a nightly machine does not have and which we never type for — CAPTCHA/2-step) or needs a
// "name twin" whose set-up includes a rename INSIDE QuickBooks. A test that skipped those steps would pass while proving nothing (Rule 115).
//
// 10000845 runs at a location with NO QuickBooks link (default "South Dallas Service Center" — Settings → QuickBooks there shows
// "Connect to QuickBooks", ev/qb-link/). The user's current location is server-side: the test switches it and switches back in `finally`.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, workOrderAt, billTo, fixedLine, completeLines, view, call, nm } from '../fixtures/api.js';
import { clickCreateInvoice, norm, settleAfterCreateInvoice, openCustomer } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';

const NOQB = process.env.BT_NOQB_LOCATION || 'South Dallas Service Center';

test.describe('16 · QuickBooks sync', () => {
  test('10000845 · Without QuickBooks, invoicing a work order billed to a payer works as usual @c10000845', async ({ s, page }) => {
    const d = (await call(s, '/api/staff/my-workplaces')).j?.data; const list: any[] = Array.isArray(d) ? d : (d?.workplaces || d?.collection || []);
    const home = list.find((w) => String(w.id) === process.env.BT_WORKPLACE_ID); const other = list.find((w) => String(w.name).startsWith(NOQB));
    expect(other, `site precondition: a location "${NOQB}" without a QuickBooks link`).toBeTruthy();
    const go = (w: any) => call(s, '/api/iam/change-location', { workplace_id: w.id, workplace_timezone: w.timezone || 'America/Chicago' }, 'POST', String(w.id));
    const keep = process.env.BT_WORKPLACE_ID; expect((await go(other)).status).toBeLessThan(300); process.env.BT_WORKPLACE_ID = String(other.id);
    try {
      const F = nm('BT-S17-5 Fleet'), P = nm('BT-S17-5 Payer'); const f = await customer(s, F); const p = await customer(s, P);
      const W = await workOrderAt(s, f, await asset(s, f, 'BT-S17-5 Unit')); await billTo(s, W.id, p); await fixedLine(s, W.id, '100.00'); await completeLines(s, W.id);
      await openFinance(page, W.id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await expect(ci).toBeVisible(); await stepShot(page, 1);   // step 1
      await clickCreateInvoice(page, ci);
      const err = norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' ')); expect(err, 'no error message').not.toMatch(/error|failed|quickbooks/i);
      await settleAfterCreateInvoice(page); expect((await view(s, W.id)).status).toMatch(/invoiced/i); await expect(page.locator('body')).toContainText(/Invoiced/); await stepShot(page, 2);   // step 2
      await openCustomer(page, p); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(4000); await stepShot(page, 3);   // step 3
      const h = (await page.locator('main thead th:visible').allInnerTexts()).map((x) => norm(x.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, ''))); const ci2 = h.indexOf('Customer'); expect(ci2, 'a Customer column').toBeGreaterThan(-1);
      const r = page.locator('main tbody tr:visible').filter({ hasText: W.number.replace(/^INV-/, '') }).first(); await expect(r).toBeVisible(); expect(norm(await r.locator('td').nth(ci2).innerText())).toBe(F);
    } finally { process.env.BT_WORKPLACE_ID = keep; if (home) await go(home); }
  });
});

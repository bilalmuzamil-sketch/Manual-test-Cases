// zz-coredown — ONE-OFF manual-assist script for SV-14105 check 5 / TMS run 62 test 587677 (S16-E3: "the portal cannot reach ShopView for the
// deposit check"). NOT part of the suite: it skips unless BT_COREDOWN=1. Agreed with Nemanja and Dipesh (Slack group thread, 15 Dec 2026): core on
// sv12289 is taken offline for ~10 minutes; before it goes down, portal-1 is open as shop admin with the deposit window on a work order.
// Expected (Nemanja, quoting the PRD rule): while core is down "Continue to checkout" gives "Something went wrong, try again", no Stripe page and no
// payment; at most 6 tries a minute; once core is back the same click reaches the Stripe page.
// Control: the operator creates /tmp/claude-0/coredown/down when Nemanja says core is down and /tmp/claude-0/coredown/up when he says it is back.
// Every attempt is logged to /tmp/claude-0/coredown/status.log and screenshotted into build/bill-to/run62/ev/coredown-1215/.
import { test, expect } from '../fixtures/test.js';
import { customer, workOrder, billTo, approve, nm, call } from '../fixtures/api.js';
import { norm } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import fs from 'node:fs';
import type { Page } from 'playwright/test';

const DIR = '/tmp/claude-0/coredown', EV = '/home/user/Manual-test-Cases/build/bill-to/run62/ev/coredown-1215';
const log = (m: string) => { const l = `${new Date().toISOString().slice(11, 19)} ${m}`; fs.appendFileSync(`${DIR}/status.log`, l + '\n'); console.log(l); };
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
const has = (f: string) => fs.existsSync(`${DIR}/${f}`);

test.describe('zz · core offline deposit check (one-off)', () => {
  test.skip(process.env.BT_COREDOWN !== '1', 'one-off: run with BT_COREDOWN=1 during the agreed core outage');
  test.describe.configure({ timeout: 100 * 60_000 });

  test('S16-E3 · deposit check while core is offline, then after it is back', async ({ s, page }) => {
    fs.mkdirSync(DIR, { recursive: true }); fs.mkdirSync(EV, { recursive: true });
    const F = await customer(s, nm('BT-S16-E3 Fleet')), P = nm('BT-S16-E3 Payer'); const p = await customer(s, P);
    const W = await workOrder(s, F, 'BT-S16-E3 Unit'); await billTo(s, W.id, p); await approve(s, W.id); log(`work order ${W.number} (${W.id}) billed to ${P}`);
    // Finance → Add Deposit 25.00 → Collect In Portal → the portal's "Collect a deposit" window (portal-1, signed in as the shop admin)
    await openFinance(page, W.id); await page.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await page.waitForTimeout(2500);
    await page.locator('.q-dialog:visible').last().locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await page.waitForTimeout(800);
    const btn = page.getByRole('button', { name: 'Collect In Portal' }).first(); expect(await btn.isEnabled(), 'Collect In Portal is enabled').toBe(true);
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }); await btn.click(); const np = await pop; await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000);
    await expect(np.getByText('Collect a deposit').first()).toBeVisible();
    await np.getByRole('button', { name: 'Continue online' }).click(); await np.waitForTimeout(6000);
    await expect(np.getByText(/Total charge/).first().locator('xpath=..')).toContainText('25.00');
    const ready = np.url(); await np.screenshot({ path: `${EV}/00-ready.png` }); log(`READY — portal deposit window open at ${ready}; waiting for ${DIR}/down`);
    for (let t = 0; t < 90 * 6 && !has('down'); t++) await sleep(10_000);
    expect(has('down'), 'core went down within 90 minutes').toBe(true);

    const attempt = async (n: string): Promise<{ stripe: boolean; msg: string }> => {
      let ct = np.getByRole('button', { name: /Continue to checkout/i }).first();
      if (!(await ct.isVisible().catch(() => false))) { await np.goto(ready, { waitUntil: 'domcontentloaded' }).catch(() => {}); await np.waitForTimeout(6000); ct = np.getByRole('button', { name: /Continue to checkout/i }).first(); }
      if (!(await ct.isVisible().catch(() => false))) { const c = np.getByRole('button', { name: 'Continue online' }); if (await c.isVisible().catch(() => false)) { await c.click(); await np.waitForTimeout(6000); } }
      await ct.click({ timeout: 15_000 }).catch((e) => log(`${n}: click failed ${String(e).slice(0, 120)}`)); await np.waitForTimeout(8000);
      const pages = page.context().pages(); const q = pages[pages.length - 1]; const url = q.url();
      const body = norm(await q.locator('body').innerText().catch(() => '')); const stripe = /checkout\.stripe\.com/.test(url) || (await q.locator('iframe[src*="stripe"]').count().catch(() => 0)) > 0;
      const msg = (body.match(/Something went wrong[^.]*\.?( try again\.?)?/i) || [])[0] || body.slice(0, 160);
      await q.screenshot({ path: `${EV}/${n}.png` }).catch(() => {}); log(`${n}: stripe=${stripe} url=${url.slice(0, 90)} | ${msg}`);
      if (stripe && q !== np) await q.close().catch(() => {}); else if (stripe) await np.goto(ready).catch(() => {});
      return { stripe, msg };
    };
    let i = 0; const down: { stripe: boolean; msg: string }[] = [];
    while (!has('up') && i < 40) { i++; down.push(await attempt(`down-${String(i).padStart(2, '0')}`)); for (let w = 0; w < 4 && !has('up'); w++) await sleep(3_000); }   // ~5 a minute
    log(`core back (up file) after ${i} attempts while down; waiting 20 s`); await sleep(20_000);
    let after = { stripe: false, msg: '' }; for (let k = 1; k <= 5 && !after.stripe; k++) { after = await attempt(`up-${k}`); if (!after.stripe) await sleep(12_000); }
    // no payment created while down: the work order has no deposit (read on the shop side once core is back)
    const v = (await call(s, `/api/work-orders/${W.id}/deposits`)).j; log(`deposits on the work order after the test: ${JSON.stringify(v).slice(0, 300)}`);
    await openFinance(page, W.id); const fin = norm(await page.locator('main').innerText()); await page.screenshot({ path: `${EV}/90-finance-after.png` }); log(`finance shows deposit: ${/DEP-\d+/.test(fin)}`);
    expect(down.length, 'at least one try while core was down').toBeGreaterThan(0);
    expect(down.filter((d) => d.stripe), 'no Stripe page while core was down').toEqual([]);
    for (const d of down) expect(d.msg, 'the refusal message while core was down').toMatch(/Something went wrong/i);
    expect(after.stripe, 'after core is back the same click reaches the Stripe page').toBe(true);
  });
});

// 15 · Customer portal — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Passed by hand from sv12289 (10 Dec 2026, run62/s20.mjs) before it was automated (Rule 115).
// Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 16 (customer portal) — quoted in the manual case.
// SITE: run with BT_APP = the shop site the portal accepts (sv12289 — the portal's sso-login allows only that origin; qb1 gets "Unable to connect
// to the Customer Portal", L0811). The card is Stripe's PUBLIC test card in Stripe's "Sandbox" checkout — no real money moves.
// Never bypasses a CAPTCHA: if a challenge shows, the test FAILS saying so (it is never solved or skipped around).
// Not automated yet: 10000839 and 10005956 (they sign in to the portal as a contact — need a portal contact's email + password; README),
// and the Failed / Blocked portal cases waiting on SV-14101 / SV-14102 / SV-14105.
import { test, expect } from '../fixtures/test.js';
import { customer, workOrder, billTo, approve, nm } from '../fixtures/api.js';
import { openCustomer, norm } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import type { Page } from 'playwright/test';

async function field(q: Page, sel: string) { for (let t = 0; t < 20; t++) { for (const f of q.frames()) { const l = f.locator(sel).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) return l; } await q.waitForTimeout(1000); } return null; }
async function typeIn(q: Page, sel: string, v: string) { const l = await field(q, sel); expect(l, `checkout field ${sel}`).toBeTruthy(); await l!.click(); await l!.pressSequentially(v, { delay: 40 }); }
async function depositsOf(page: Page, id: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Deposits/ }).first().click(); await page.waitForTimeout(6000); }

test.describe('15 · Customer portal', () => {
  test.describe.configure({ timeout: 10 * 60_000 });

  test('10000838 · A deposit link paid with the Bill To unchanged lands on the payer\'s Deposits tab @c10000838', async ({ s, page }) => {
    const F = nm('BT-S16-5 Fleet'), P = nm('BT-S16-5 Payer'); const f = await customer(s, F); const p = await customer(s, P);
    const W = await workOrder(s, f, 'BT-S16-5 Unit'); await billTo(s, W.id, p); await approve(s, W.id);
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText())).not.toMatch(/DEP-\d+/);                               // step 1: no deposit
    await page.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await page.waitForTimeout(2500);                 // step 2
    const d = page.locator('.q-dialog:visible').last(); await d.locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await page.waitForTimeout(800);
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }); await page.getByRole('button', { name: 'Collect In Portal' }).first().click(); const np = await pop;
    await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000); await expect(np.getByText('Collect a deposit').first(), 'the portal opens with "Collect a deposit"').toBeVisible();
    await np.getByRole('button', { name: 'Continue online' }).click(); await np.waitForTimeout(6000);                                         // step 3
    const ct = np.getByRole('button', { name: /Continue to checkout/i }).or(np.getByRole('link', { name: /Continue to checkout/i })).first(); await expect(ct).toBeVisible(); await ct.click(); await np.waitForTimeout(12000);
    const pages = page.context().pages(); const q = pages[pages.length - 1]; expect(q.url(), 'Stripe checkout').toMatch(/checkout\.stripe\.com/);
    await expect(q.getByText(/CA\$25\.00|\$25\.00/).first(), 'the payment page is for $25.00').toBeVisible();
    await typeIn(q, '#cardNumber, input[name="number"], input[autocomplete="cc-number"]', '4242424242424242');                                // step 4
    await typeIn(q, '#cardExpiry, input[name="expiry"], input[autocomplete="cc-exp"]', '1234'); await typeIn(q, '#cardCvc, input[name="cvc"], input[autocomplete="cc-csc"]', '123');
    await typeIn(q, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]', 'ZZ Test Payer');
    if (await field(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]')) await typeIn(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]', '12345');
    let pb = null as any; for (let t = 0; t < 15 && !pb; t++) { for (const fr of q.frames()) { const l = fr.getByRole('button', { name: /^\s*Pay\s*$/ }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { pb = l; break; } } if (!pb) await q.waitForTimeout(1000); }
    expect(pb, 'the Pay button').toBeTruthy(); await pb.click();
    for (let t = 0; t < 40; t++) { await q.waitForTimeout(1500); const cap = await q.locator('iframe[src*="hcaptcha"][style*="visibility: visible"], iframe[title*="challenge" i]').count(); expect(cap, 'a CAPTCHA showed — stopped (never bypassed)').toBe(0); if (!/checkout\.stripe\.com/.test(q.url())) break; }
    expect(q.url(), 'the payment went through (left the checkout)').not.toMatch(/checkout\.stripe\.com/);
    let rows: string[] = []; for (let t = 0; t < 6; t++) { await depositsOf(page, p); rows = (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((r) => r.includes(W.number)); if (rows.length) break; await page.waitForTimeout(10_000); }
    expect(rows.length, 'the $25.00 deposit is on the payer\'s Deposits tab').toBeGreaterThan(0); expect(rows[0]).toContain('$25.00');                // step 5
    await depositsOf(page, f); expect((await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((r) => r.includes(W.number)), 'no deposit on the Fleet').toHaveLength(0);   // step 6
    await expect(page.locator('main tbody tr:visible, main').first(), 'positive control: the Deposits tab loaded').toBeVisible();
  });
});

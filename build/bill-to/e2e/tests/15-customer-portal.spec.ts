// 15 · Customer portal — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Passed by hand from sv12289 (10 Dec 2026, run62/s20.mjs) before it was automated (Rule 115).
// Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 16 (customer portal) — quoted in the manual case.
// SITE: run with BT_APP = the shop site the portal accepts (sv12289 — the portal's sso-login allows only that origin; qb1 gets "Unable to connect
// to the Customer Portal", L0811). The card is Stripe's PUBLIC test card in Stripe's "Sandbox" checkout — no real money moves.
// Never bypasses a CAPTCHA: if a challenge shows, the test FAILS saying so (it is never solved or skipped around).
// 10000839 and 10005956 sign in to the portal AS A CUSTOMER CONTACT, so they need settings (never committed): BT_PORTAL_EMAIL + BT_PORTAL_PASS of a
// registered portal contact, BT_PORTAL_CUSTOMER_ID = that contact's customer, BT_PORTAL_URL (default the QA portal below). Without them they SKIP and say so.
// 15 Dec 2026 (after Dipesh's portal fixes SV-14101/14102/14105, portal-1 branch SV-12318 6b96c21, each passed BY HAND first — run62/sp16r.mjs, s33p2.mjs,
// s20.mjs, sp16t.mjs): 10000832, 10000833, 10005188 and 10006519 sign in as the portal contact of BT_PORTAL_CUSTOMER_ID; 10006519 also needs a SECOND contact
// of another customer (BT_PORTAL2_EMAIL, BT_PORTAL2_PASS, BT_PORTAL2_CUSTOMER_ID) — without them they SKIP and say so. 10000837 and 10006520 need no contact.
// 10006520 needs a card reader registered for the location (portal → Settings: Point of Sale; on the QA site the simulated "ZZ BT simulated reader").
// Not automated (README): 10000834 and 10006518 (the result is an email in a real mailbox), 10006521 (needs an Interac card the reader simulator does not
// offer — 16 Dec: 10006528 below shows how to get one), 10006522 (needs a developer to cut the portal off from ShopView).
import { test, expect, stepShot, evDir } from '../fixtures/test.js';
import { customer, workOrder, billTo, approve, nm, STAMP, fixedLine, completeLines, invoiceExact, call, makeComplete, invoiceWO, view } from '../fixtures/api.js';
import { openCustomer, norm, pick } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import type { Page } from 'playwright/test';
import * as fsm from 'node:fs';

async function field(q: Page, sel: string) { for (let t = 0; t < 20; t++) { for (const f of q.frames()) { const l = f.locator(sel).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) return l; } await q.waitForTimeout(1000); } return null; }
async function typeIn(q: Page, sel: string, v: string) { const l = await field(q, sel); expect(l, `checkout field ${sel}`).toBeTruthy(); await l!.click(); await l!.pressSequentially(v, { delay: 40 }); }
async function depositsOf(page: Page, id: string) { await openCustomer(page, id); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Deposits/ }).first().click(); await page.waitForTimeout(6000); }

test.describe('15 · Customer portal', () => {
  test.describe.configure({ timeout: 10 * 60_000 });

  test('10000838 · A deposit link paid with the Bill To unchanged lands on the payer\'s Deposits tab @c10000838', async ({ s, page }) => {
    const F = nm('BT-S16-5 Fleet'), P = nm('BT-S16-5 Payer'); const f = await customer(s, F); const p = await customer(s, P);
    const W = await workOrder(s, f, 'BT-S16-5 Unit'); await billTo(s, W.id, p); await approve(s, W.id);
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText())).not.toMatch(/DEP-\d+/); await stepShot(page, 1);                               // step 1: no deposit
    await page.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await page.waitForTimeout(2500); await stepShot(page, 2);                 // step 2
    const d = page.locator('.q-dialog:visible').last(); await d.locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await page.waitForTimeout(800);
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }); await page.getByRole('button', { name: 'Collect In Portal' }).first().click(); const np = await pop;
    await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000); await expect(np.getByText('Collect a deposit').first(), 'the portal opens with "Collect a deposit"').toBeVisible();
    await np.getByRole('button', { name: 'Continue online' }).click(); await np.waitForTimeout(6000); await stepShot(page, 3);                                         // step 3
    const ct = np.getByRole('button', { name: /Continue to checkout/i }).or(np.getByRole('link', { name: /Continue to checkout/i })).first(); await expect(ct).toBeVisible(); await ct.click(); await np.waitForTimeout(12000);
    const pages = page.context().pages(); const q = pages[pages.length - 1]; expect(q.url(), 'Stripe checkout').toMatch(/checkout\.stripe\.com/);
    await expect(q.getByText(/CA\$25\.00|\$25\.00/).first(), 'the payment page is for $25.00').toBeVisible();
    await typeIn(q, '#cardNumber, input[name="number"], input[autocomplete="cc-number"]', '4242424242424242'); await stepShot(q, 4);                                // step 4
    await typeIn(q, '#cardExpiry, input[name="expiry"], input[autocomplete="cc-exp"]', '1234'); await typeIn(q, '#cardCvc, input[name="cvc"], input[autocomplete="cc-csc"]', '123');
    await typeIn(q, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]', 'ZZ Test Payer');
    if (await field(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]')) await typeIn(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]', '12345');
    let pb = null as any; for (let t = 0; t < 15 && !pb; t++) { for (const fr of q.frames()) { const l = fr.getByRole('button', { name: /^\s*Pay\s*$/ }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { pb = l; break; } } if (!pb) await q.waitForTimeout(1000); }
    expect(pb, 'the Pay button').toBeTruthy(); await pb.click();
    for (let t = 0; t < 40; t++) { await q.waitForTimeout(1500); const cap = await q.locator('iframe[src*="hcaptcha"][style*="visibility: visible"], iframe[title*="challenge" i]').count(); expect(cap, 'a CAPTCHA showed — stopped (never bypassed)').toBe(0); if (!/checkout\.stripe\.com/.test(q.url())) break; }
    expect(q.url(), 'the payment went through (left the checkout)').not.toMatch(/checkout\.stripe\.com/);
    let rows: string[] = []; for (let t = 0; t < 6; t++) { await depositsOf(page, p); rows = (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((r) => r.includes(W.number)); if (rows.length) break; await page.waitForTimeout(10_000); }
    expect(rows.length, 'the $25.00 deposit is on the payer\'s Deposits tab').toBeGreaterThan(0); expect(rows[0]).toContain('$25.00'); await stepShot(page, 5);                // step 5
    await depositsOf(page, f); expect((await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((r) => r.includes(W.number)), 'no deposit on the Fleet').toHaveLength(0); await stepShot(page, 6);   // step 6
    await expect(page.locator('main tbody tr:visible, main').first(), 'positive control: the Deposits tab loaded').toBeVisible();
  });
  // ---- portal sign-in as a customer contact (fresh browser, no shop cookies) ----
  const PORTAL = process.env.BT_PORTAL_URL || 'https://shopview-portal-feature-branch-xn74b9.laravel.cloud';
  const portalReady = () => !!(process.env.BT_PORTAL_EMAIL && process.env.BT_PORTAL_PASS && process.env.BT_PORTAL_CUSTOMER_ID);
  const portal2Ready = () => !!(process.env.BT_PORTAL2_EMAIL && process.env.BT_PORTAL2_PASS && process.env.BT_PORTAL2_CUSTOMER_ID);
  async function portalPage(s: any, who: 1 | 2 = 1) { const E = who === 2 ? process.env.BT_PORTAL2_EMAIL! : process.env.BT_PORTAL_EMAIL!, PW = who === 2 ? process.env.BT_PORTAL2_PASS! : process.env.BT_PORTAL_PASS!; const ctx = await s.browser.newContext({ viewport: { width: 1440, height: 900 }, ignoreHTTPSErrors: true }); const q = await ctx.newPage();
    await q.goto(PORTAL + '/login', { waitUntil: 'domcontentloaded', timeout: 60_000 }); await q.waitForTimeout(4000);
    await q.locator('input[type=email], input[name=email]').first().fill(E); await q.locator('input[type=password]').first().fill(PW);
    await q.getByRole('button', { name: /Log in|Sign in|Login/i }).first().click(); await q.waitForTimeout(7000); expect(q.url(), 'signed in to the portal').not.toMatch(/\/login/); return { ctx, q }; }
  async function openPortalInvoice(q: Page, number: string) { let row = q.locator('tr, a, [role=row]').filter({ hasText: number }).first();
    for (let t = 0; t < 8 && !(await row.count()); t++) { await q.goto(PORTAL + '/invoices', { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(8000); row = q.locator('tr, a, [role=row]').filter({ hasText: number }).first(); }
    await expect(row, `${number} is listed in the portal`).toBeVisible(); await row.click(); await q.waitForTimeout(7000); }

  // ---- SV-14205 (one-off ticket check, 15 Dec 2026; runs only with BT_SV14205=1): a full refund of a portal Pay Now payment sends "Refund processing"
  // and "Refund succeeded" to the shop admin (Payment Notifications on) and to the paying contact, each once. Steps from Dipesh's comment on SV-14205:
  // pay an unpaid invoice with Pay Now using 4000 0000 0000 0077 (lands in the available balance), then Payments → that payment → Refund the full amount.
  // The mailbox check is done afterwards (Gmail). Every screen is saved to build/bill-to/run62/ev/SV-14205/ and logged.
  // ---- SV-14207 (17 Dec 2026, Staging): portal terminal invoice payment for a REFUSED invoice must answer 4xx with the real reason, never 500
  // "Unable to create terminal payment. Please try again." One-off, env-gated: BT_SV14207=1 (+ the portal contact settings). Evidence → run62/ev/SV-14207/.
  // Part 0 registers Stripe's simulated reader (test mode, registration code simulated-wpe) for this location on the portal, as p302_pos.mjs did on the QA site.
  const EV207 = evDir('SV-14207');
  const log207 = (m: string) => { fsm.mkdirSync(EV207, { recursive: true }); const l = `${new Date().toISOString()} ${m}`; fsm.appendFileSync(EV207 + '/log.txt', l + '\n'); console.log(l); };
  let n207 = 0; const shot207 = async (q: Page, name: string) => { fsm.mkdirSync(EV207, { recursive: true }); n207++; await q.screenshot({ path: `${EV207}/${String(n207).padStart(2, '0')}-${name}.png` }).catch(() => {}); };

  test('SV-14207 part 0 · a simulated card reader for this location on the portal @sv14207pos', async ({ page }) => {
    test.skip(process.env.BT_SV14207 !== '1', 'one-off ticket check: BT_SV14207=1'); test.setTimeout(10 * 60_000);
    const LOCN = process.env.BT_POS_LOCATION || 'Staging Lethbridge - 4310'; const ap = await adminPortal(page);
    await ap.goto(new URL('/terminal/pos', ap.url()).href, { waitUntil: 'domcontentloaded' }); await ap.waitForTimeout(7000); await shot207(ap, 'pos-page');
    await ap.getByText('Select location', { exact: true }).last().click().catch(() => {}); await ap.waitForTimeout(2000);
    await ap.getByText(LOCN, { exact: true }).last().click({ timeout: 10_000 }).catch((e) => log207('pick location: ' + String(e).slice(0, 120))); await ap.waitForTimeout(8000);
    let body = norm(await ap.locator('main').first().innerText()); log207('POS page: ' + body.slice(0, 600)); await shot207(ap, 'pos-location');
    if (!/ZZ BT simulated reader/.test(body)) {
      const mk = ap.getByRole('button', { name: 'Create Location' }); if (await mk.count()) { await mk.click(); await ap.waitForTimeout(10_000); log207('Create Location pressed: ' + norm(await ap.locator('main').first().innerText()).slice(0, 300)); }
      await ap.locator('button:visible').filter({ hasText: /Register\s*Simulate/ }).first().click(); await ap.waitForTimeout(4000); await shot207(ap, 'register-window');
      await ap.locator('input#registration-code').fill('simulated-wpe'); await ap.locator('input[placeholder="e.g., Front Desk, Checkout 1"]').fill('ZZ BT simulated reader');
      await ap.getByRole('button', { name: 'Register Reader' }).click(); await ap.waitForTimeout(12_000);
      body = norm(await ap.locator('main').first().innerText()); log207('after register: ' + body.slice(0, 600)); await shot207(ap, 'registered');
    }
    expect(body, 'the simulated reader is listed for the location').toMatch(/ZZ BT simulated reader/);
  });

  test('SV-14207 · terminal invoice payment of a refused invoice answers 4xx with the reason, never 500 @sv14207', async ({ s, page }) => {
    test.skip(process.env.BT_SV14207 !== '1' || !portalReady() || !portal2Ready(), 'one-off ticket check: BT_SV14207=1 and both portal contacts'); test.setTimeout(25 * 60_000);
    const cid = process.env.BT_PORTAL_CUSTOMER_ID!, cid2 = process.env.BT_PORTAL2_CUSTOMER_ID!;
    const W = await invoicedJob(s, cid, 'BT-SV14207 Unit', '30.00'); log207(`case 1: unpaid invoice for work order ${W.number} ($30.00, customer A), build ${await page.evaluate(() => document.querySelector('meta[name=app-version]')?.getAttribute('content')).catch(() => null)}`);
    // Step 1: shop admin → the invoice → pay on the terminal → reader step, NOT sending yet
    await openFinance(page, W.id); await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3500); await shot207(page, 'shop-payment-window');
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }).catch(() => null);
    await page.locator('.q-dialog:visible').last().getByRole('button', { name: /Send to Terminal/i }).first().click(); const np0 = await pop; const tp = np0 || page; await tp.waitForLoadState().catch(() => {}); await tp.waitForTimeout(9000);
    log207('terminal page: ' + tp.url().slice(0, 90) + ' | ' + norm(await tp.locator('body').innerText()).slice(0, 500)); await shot207(tp, 'terminal-page');
    const cont = tp.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last(); if (await cont.count()) { await cont.click(); await tp.waitForTimeout(5000); }
    const send = tp.getByRole('button', { name: 'Send to Terminal' }).last();
    if (!(await send.isEnabled().catch(() => false))) { await tp.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click().catch(() => {}); await tp.waitForTimeout(1500); await tp.getByText(/ZZ BT simulated reader/).last().click().catch(() => {}); await tp.waitForTimeout(2000); }
    await expect(send, 'step 1: at the reader step, Send to Terminal ready').toBeEnabled({ timeout: 20_000 }); await shot207(tp, 'step1-reader-ready');
    // Step 2: portal contact A pays the same invoice in full with Pay Now (Stripe test card 4000 0000 0000 0077)
    const { ctx, q } = await portalPage(s);
    try {
      await portalList(q, [W.number]); await rowOf(q, W.number).click(); await q.waitForTimeout(6000); await shot207(q, 'step2-portal-invoice');
      await q.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).first().click(); await q.waitForTimeout(6000);
      const go = q.getByRole('button', { name: /Continue to checkout|Pay \$|^\s*Pay\s*$/i }).or(q.getByRole('link', { name: /Continue to checkout/i })).last();
      if (!/checkout\.stripe\.com/.test(q.url()) && await go.count()) { await go.click().catch(() => {}); await q.waitForTimeout(12_000); }
      const c = ctx.pages()[ctx.pages().length - 1];
      await typeIn(c, '#cardNumber, input[name="number"], input[autocomplete="cc-number"]', '4000000000000077');
      await typeIn(c, '#cardExpiry, input[name="expiry"], input[autocomplete="cc-exp"]', '1234'); await typeIn(c, '#cardCvc, input[name="cvc"], input[autocomplete="cc-csc"]', '123');
      if (await field(c, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]')) await typeIn(c, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]', 'ZZ Test Contact');
      if (await field(c, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]')) await typeIn(c, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]', '12345');
      let pb = null as any; for (let t = 0; t < 15 && !pb; t++) { for (const fr of c.frames()) { const l = fr.getByRole('button', { name: /^\s*Pay\b/ }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { pb = l; break; } } if (!pb) await c.waitForTimeout(1000); }
      expect(pb, 'the checkout Pay button').toBeTruthy(); await pb.click();
      for (let t = 0; t < 40; t++) { await c.waitForTimeout(1500); expect(await c.locator('iframe[src*="hcaptcha"][style*="visibility: visible"], iframe[title*="challenge" i]').count(), 'a CAPTCHA showed — stopped (never bypassed)').toBe(0); if (!/checkout\.stripe\.com/.test(c.url())) break; }
      await c.waitForTimeout(8000);
    } finally { await ctx.close(); }
    let v = await view(s, W.id); for (let t = 0; t < 10 && Number(v.invoice_balance) > 0; t++) { await page.waitForTimeout(6000); v = await view(s, W.id); }
    log207(`step 2: after Pay Now — ShopView status ${v.status}, balance ${v.invoice_balance}`); expect(Number(v.invoice_balance), 'step 2: the portal payment settled the invoice in full').toBe(0);
    // Step 3: back to the reader step → Send to Terminal → what answers?
    const calls: any[] = []; let reqTpl: any = null;
    tp.on('response', async (r) => { if (/\/terminal\/payments(\?|$)/.test(r.url()) && r.request().method() === 'POST') { const b = await r.text().catch(() => ''); calls.push({ status: r.status(), body: b.slice(0, 600) }); reqTpl ||= { url: r.url(), headers: r.request().headers(), data: r.request().postData() }; } });
    await tp.bringToFront(); await send.click(); await tp.waitForTimeout(8000); const onScreen = norm(await tp.locator('body').innerText()).slice(-700); await shot207(tp, 'step3-after-send');
    log207('step 3: POST /terminal/payments → ' + JSON.stringify(calls) + ' | screen: ' + onScreen);
    fsm.writeFileSync(EV207 + '/case1.json', JSON.stringify({ wo: W.number, calls, onScreen, request: reqTpl ? { url: reqTpl.url, data: reqTpl.data } : null }, null, 1));
    expect(calls.length, 'step 3: the portal sent the terminal payment').toBeGreaterThan(0);
    // Cases 2 and 3: the same call, replayed from this page with its own headers, (2) two invoices with DIFFERENT payers, (3) an invoice id this shop does not have.
    const replay = async (tag: string, ids: string[]) => { if (!reqTpl) return null; let body: any = {}; try { body = JSON.parse(reqTpl.data || '{}'); } catch {} body.invoice_ids = ids;
      const h = Object.fromEntries(Object.entries(reqTpl.headers).filter(([k]) => /^(accept|content-type|x-xsrf-token|x-csrf-token|x-requested-with)$/i.test(k)));
      const r = await tp.evaluate(async ([u, hh, b]) => { const x = await fetch(u as string, { method: 'POST', credentials: 'include', headers: hh as any, body: b as string }); return { status: x.status, body: (await x.text()).slice(0, 600) }; }, [reqTpl.url, h, JSON.stringify(body)] as const);
      log207(`${tag}: ${JSON.stringify(ids)} → ${JSON.stringify(r)}`); fsm.writeFileSync(`${EV207}/${tag}.json`, JSON.stringify({ sent: body, answer: r }, null, 1)); return r; };
    const A2 = await invoicedJob(s, cid, 'BT-SV14207 A2 Unit', '20.00'); const B2 = await invoicedJob(s, cid2, 'BT-SV14207 B2 Unit', '20.00');
    const ia = (await view(s, A2.id)).invoice_id, ib = (await view(s, B2.id)).invoice_id; log207(`case 2 invoices: ${A2.number} (payer A) ${ia}, ${B2.number} (payer B) ${ib}`);
    await replay('case2-different-payers', [ia, ib]);
    await replay('case3-not-this-shop', ['00000000-0000-4000-8000-000000000207']);
  });

  test('SV-14205 · A full refund of a portal Pay Now payment (refund emails) @sv14205', async ({ s, page }) => {
    test.skip(process.env.BT_SV14205 !== '1' || !portalReady(), 'one-off ticket check: BT_SV14205=1 and the portal contact settings');
    test.setTimeout(20 * 60_000); const fs = await import('node:fs'); const EV = evDir('SV-14205'); fs.mkdirSync(EV, { recursive: true });
    const log = (m: string) => { const l = `${new Date().toISOString()} ${m}`; fs.appendFileSync(EV + '/log.txt', l + '\n'); console.log(l); }; let n = 0; const shot = async (q: Page, name: string) => { n++; await q.screenshot({ path: `${EV}/${String(n).padStart(2, '0')}-${name}.png` }).catch(() => {}); };
    const cid = process.env.BT_PORTAL_CUSTOMER_ID!; const W = await invoicedJob(s, cid, 'BT-SV14205 Unit', '30.00'); log(`invoice for work order ${W.number} ($30.00), customer ${cid}`);
    const { ctx, q } = await portalPage(s);
    try {
      await portalList(q, [W.number]); await rowOf(q, W.number).click(); await q.waitForTimeout(6000); await shot(q, 'portal-invoice'); await stepShot(q, 1);                // step 1
      await q.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).first().click(); await q.waitForTimeout(6000); await shot(q, 'pay-window'); log('pay window: ' + norm(await q.locator('body').innerText()).slice(-400));
      const go = q.getByRole('button', { name: /Continue to checkout|Pay \$|^\s*Pay\s*$/i }).or(q.getByRole('link', { name: /Continue to checkout/i })).last();
      if (!/checkout\.stripe\.com/.test(q.url()) && await go.count()) { await go.click().catch(() => {}); await q.waitForTimeout(12000); }
      const c = ctx.pages()[ctx.pages().length - 1]; log('payment page: ' + c.url().slice(0, 80)); await shot(c, 'checkout');
      await typeIn(c, '#cardNumber, input[name="number"], input[autocomplete="cc-number"]', '4000000000000077');
      await typeIn(c, '#cardExpiry, input[name="expiry"], input[autocomplete="cc-exp"]', '1234'); await typeIn(c, '#cardCvc, input[name="cvc"], input[autocomplete="cc-csc"]', '123');
      if (await field(c, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]')) await typeIn(c, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]', 'ZZ Test Contact');
      if (await field(c, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]')) await typeIn(c, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]', '12345');
      let pb = null as any; for (let t = 0; t < 15 && !pb; t++) { for (const fr of c.frames()) { const l = fr.getByRole('button', { name: /^\s*Pay\b/ }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { pb = l; break; } } if (!pb) await c.waitForTimeout(1000); }
      expect(pb, 'the Pay button').toBeTruthy(); await shot(c, 'card-filled'); await pb.click(); log('paid at ' + new Date().toISOString());
      for (let t = 0; t < 40; t++) { await c.waitForTimeout(1500); const cap = await c.locator('iframe[src*="hcaptcha"][style*="visibility: visible"], iframe[title*="challenge" i]').count(); expect(cap, 'a CAPTCHA showed — stopped (never bypassed)').toBe(0); if (!/checkout\.stripe\.com/.test(c.url())) break; }
      await c.waitForTimeout(6000); await shot(c, 'after-pay'); log('after pay: ' + c.url().slice(0, 80) + ' | ' + norm(await c.locator('body').innerText()).slice(0, 300));
    } finally { await ctx.close(); }
    await refundInPortal(s, page, W.number, EV, log, shot);
  });
  /** SV-14205 step 2: the shop admin's portal → Payments → search the reference → the row's Actions button (circular-arrow "refund" icon) → refund the full amount. */
  async function refundInPortal(s: any, page: Page, ref: string, EV: string, log: (m: string) => void, shot: (q: Page, n: string) => Promise<void>) {
    const ap = await adminPortal(page); await ap.goto(new URL('/payments', ap.url()).href, { waitUntil: 'domcontentloaded' }); await ap.waitForTimeout(7000);
    const sb = ap.locator('main input:visible').first(); await sb.click(); await sb.pressSequentially(ref, { delay: 30 }); await ap.waitForTimeout(5000);
    const prow = ap.locator('tbody tr').filter({ hasText: ref.replace(/^S12289-/, '') }).first(); await expect(prow, `the payment for ${ref} is listed in the portal Payments`).toBeVisible(); await shot(ap, 'admin-payments');
    log('payments row: ' + norm(await prow.innerText()));
    await prow.locator('button').last().click(); await ap.waitForTimeout(3000); let fr: any = null; for (let t = 0; t < 20 && !fr; t++) { for (const f of ap.frames()) { const l = f.getByText(/Issue Refund|Refund Deposit DEP-/).filter({ visible: true }); if (await l.count().catch(() => 0)) { fr = f; break; } } if (!fr) await ap.waitForTimeout(1000); }   // 17 Dec 2026: a deposit's window is titled "Refund Deposit DEP-…"
    expect(fr, 'the Issue Refund window').toBeTruthy(); const d = fr; await shot(ap, 'refund-window');   // the portal's own modal (not role=dialog; maybe in a frame): found by its visible title
    log('refund window: ' + norm(await ap.locator('body').innerText()).slice(-700));
    // "Issue Refund": Refund amount is pre-filled and capped at the available Stripe balance (15 Dec 2026: $28.47 of a $30.00 payment, the fee kept) → Continue → confirm
    log('refund amount offered: ' + await d.locator('input:visible').first().inputValue().catch(() => ''));
    await d.getByRole('button', { name: /^\s*Continue\s*$/i }).filter({ visible: true }).first().click(); await ap.waitForTimeout(3000); await shot(ap, 'refund-confirm');
    log('confirm window: ' + norm(await ap.locator('body').innerText()).slice(-500));
    let go: any = null; for (const f of ap.frames()) { const l = f.getByRole('button', { name: /^\s*(Refund|Confirm|Yes|Issue Refund|Confirm Refund)\b/i }).filter({ visible: true }); if (await l.count().catch(() => 0)) { go = l.last(); break; } } if (go) await go.click(); log('confirm button found: ' + !!go);
    log('refund confirmed at ' + new Date().toISOString()); await ap.waitForTimeout(10000); await shot(ap, 'refund-result');
    log('after refund click: ' + norm(await ap.locator('body').innerText()).slice(0, 500));
    await ap.reload({ waitUntil: 'domcontentloaded' }); await ap.waitForTimeout(8000); const sb2 = ap.locator('main input:visible').first(); await sb2.click(); await sb2.pressSequentially(ref, { delay: 30 }); await ap.waitForTimeout(5000); await shot(ap, 'after-refund');
    log('after refund: ' + norm(await ap.locator('main').innerText()).slice(0, 600));
    await expect(ap.locator('tbody tr').filter({ hasText: ref.replace(/^S12289-/, '') }).first(), 'the payment shows as refunded').toContainText(/Refund/i);
  }
  test('SV-14205 · read the payment status afterwards (BT_SV14205_STATUS=<work order number>) @sv14205s', async ({ s, page }) => {
    test.skip(!process.env.BT_SV14205_STATUS, 'one-off: BT_SV14205_STATUS=<work order number>'); test.setTimeout(6 * 60_000); const fs = await import('node:fs'); const EV = evDir('SV-14205');
    const ap = await adminPortal(page); await ap.goto(new URL('/payments', ap.url()).href, { waitUntil: 'domcontentloaded' }); await ap.waitForTimeout(8000);
    const ref = process.env.BT_SV14205_STATUS!.replace(/^S12289-/, ''); const r = ap.locator('tbody tr').filter({ hasText: ref }).first(); await expect(r).toBeVisible();
    await ap.screenshot({ path: EV + '/16-payments-later.png' }); fs.appendFileSync(EV + '/log.txt', `${new Date().toISOString()} later status row: ${norm(await r.innerText())}\n`);
  });
  test('SV-14205 · refund only, for a payment already made (BT_SV14205_REFUND=<work order number>) @sv14205r', async ({ s, page }) => {
    test.skip(!process.env.BT_SV14205_REFUND, 'one-off: BT_SV14205_REFUND=<work order number>'); test.setTimeout(10 * 60_000);
    const fs = await import('node:fs'); const EV = evDir('SV-14205'); fs.mkdirSync(EV, { recursive: true });
    const log = (m: string) => { const l = `${new Date().toISOString()} ${m}`; fs.appendFileSync(EV + '/log.txt', l + '\n'); console.log(l); }; let n = 10; const shot = async (q: Page, name: string) => { n++; await q.screenshot({ path: `${EV}/${String(n).padStart(2, '0')}-${name}.png` }).catch(() => {}); };
    await refundInPortal(s, page, process.env.BT_SV14205_REFUND!, EV, log, shot);
  });

  test('10000839 · A self-billed customer\'s portal contact sees Pay and no Billed to line @c10000839', async ({ s }) => {
    test.skip(!portalReady(), 'needs BT_PORTAL_EMAIL, BT_PORTAL_PASS and BT_PORTAL_CUSTOMER_ID (a registered portal contact and its customer)');
    const api = await import('../fixtures/api.js'); const cid = process.env.BT_PORTAL_CUSTOMER_ID!; const W = await workOrder(s, cid, 'BT-S16-6 Unit'); await api.fixedLine(s, W.id, '90.00'); await api.completeLines(s, W.id); await api.invoiceExact(s, W.id, '90.00');
    const { ctx, q } = await portalPage(s); await stepShot(q, 1);                                                                                                   // step 1
    try { await openPortalInvoice(q, W.number); await stepShot(q, 2);                                                                                              // step 2
      const body = norm(await q.locator('body').innerText()); expect(body).toContain('90.00'); expect(body, 'no "Billed to" line').not.toMatch(/Billed to/i); const pay = q.getByRole('button', { name: /Pay( Now)?/i }).first(); await expect(pay).toBeVisible();
      await pay.click(); await q.waitForTimeout(6000); await expect(q.locator('body'), 'the payment form for $90.00 opens').toContainText(/90\.00/); await stepShot(q, 3);   // step 3
    } finally { await ctx.close(); }
  });

  test('10005956 · Portal: the work\'s customer sees a deposit without its reference number or memo @c10005956', async ({ s }) => {
    test.skip(!portalReady(), 'needs BT_PORTAL_EMAIL, BT_PORTAL_PASS and BT_PORTAL_CUSTOMER_ID (a registered portal contact and its customer)');
    const api = await import('../fixtures/api.js'); const cid = process.env.BT_PORTAL_CUSTOMER_ID!; const P = nm('BT-S16-9 Payer'); const p = await customer(s, P);
    const W = await workOrder(s, cid, 'BT-S16-9 Unit'); await billTo(s, W.id, p); await api.approve(s, W.id); const REF = `CHK-${nm('').trim()}`, MEMO = `ZZ deposit memo ${nm('').trim()}`;
    expect((await api.call(s, '/api/deposits', { workOrderId: W.id, amount: 20, paymentMethod: 'CHECK', depositDate: new Date().toISOString(), referenceNumber: REF, memo: MEMO })).status, 'deposit recorded (Check, reference, memo)').toBeLessThan(300);
    await api.makeComplete(s, W.id); await api.invoiceWO(s, W.id);
    const { ctx, q } = await portalPage(s); await stepShot(q, 1);                                                                                                   // step 1
    try { await openPortalInvoice(q, W.number); const dep = q.getByText(/Deposits applied/).first(); await expect(dep).toBeVisible(); await dep.click().catch(() => {}); await q.waitForTimeout(2500); await stepShot(q, 2);   // step 2
      const body = norm(await q.locator('body').innerText()); expect(body).toMatch(/20\.00/); expect(body).toMatch(/CHECK|Check/); expect(body, 'no reference number').not.toContain(REF); expect(body, 'no memo').not.toContain(MEMO);
    } finally { await ctx.close(); }
  });

  // ---- helpers for the 15 Dec cases ----
  /** A finished invoice of an exact amount: fixed line, completed, invoiced (the screens' own calls). Bill To first when given. */
  async function invoicedJob(s: any, cust: string, unit: string, amt: string, payer?: string) { const W = await workOrder(s, cust, unit); if (payer) await billTo(s, W.id, payer);
    await fixedLine(s, W.id, amt); await completeLines(s, W.id); await invoiceExact(s, W.id, amt); return W; }
  const rowOf = (q: Page, n: string) => q.locator('tbody tr').filter({ hasText: n }).first();
  async function portalList(q: Page, want: string[]) { for (let t = 0; t < 8; t++) { await q.goto(PORTAL + '/invoices', { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(7000);
    let all = true; for (const n of want) if (!(await rowOf(q, n).count())) all = false; if (all) return; } }
  /** "Pay several": tick every invoice offered; return the bar text ("N invoices selected · $X") and the rows that HAD a box. */
  async function tickAll(q: Page) { const boxed: string[] = []; const rows = q.locator('tbody tr'); for (let i = 0; i < await rows.count(); i++) { const cb = rows.nth(i).locator('[role=checkbox], input[type=checkbox]').first();
      if (await cb.count()) { boxed.push(norm(await rows.nth(i).innerText())); await cb.click(); await q.waitForTimeout(500); } }
    return { bar: norm(await q.getByText(/invoices? selected/i).first().innerText().catch(() => '')), boxed }; }
  /** The shop's admin side of the portal: initials (top right) → "Customer Portal" (opens a new tab). */
  async function adminPortal(page: Page) { await page.locator('header .q-avatar, header [class*="avatar" i]').last().click(); await page.waitForTimeout(2000);
    const [np] = await Promise.all([page.context().waitForEvent('page', { timeout: 30_000 }), page.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click()]);
    await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(8000); return np; }
  /** Finance → Add Deposit 25.00 → Collect In Portal; returns the portal tab with its "Collect a deposit" window. Fails with the button's own reason when greyed out. */
  async function collectInPortal(page: Page, id: string) { await openFinance(page, id); await page.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await page.waitForTimeout(2500);
    await page.locator('.q-dialog:visible').last().locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await page.waitForTimeout(800);
    const btn = page.getByRole('button', { name: 'Collect In Portal' }).first(); expect(await btn.isEnabled(), 'Collect In Portal is enabled (greyed out = no active location in the browser, fixtures/boot.ts)').toBe(true);
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }); await btn.click(); const np = await pop; await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000);
    await expect(np.getByText('Collect a deposit').first(), 'the portal opens with "Collect a deposit"').toBeVisible(); return np; }
  async function changeBillTo(page: Page, id: string, to: string) { const { openJob } = await import('../fixtures/ui.js'); await openJob(page, id); await page.waitForTimeout(2000);
    // the Customer card (with the Bill To field) sits OUTSIDE <main> on the work order page — search the whole page (15 Dec 2026)
    await pick(page, page.locator('body'), /^\s*Bill To/, to, to); }

  test('10000832 · The payer\'s portal contact can pay its invoice and sees no other job @c10000832', async ({ s }) => {
    test.skip(!portalReady(), 'needs BT_PORTAL_EMAIL, BT_PORTAL_PASS and BT_PORTAL_CUSTOMER_ID (a registered portal contact and its customer)');
    const payer = process.env.BT_PORTAL_CUSTOMER_ID!; const fleet = await customer(s, nm('BT-S16-1 Fleet'));
    const W1 = await invoicedJob(s, fleet, 'BT-S16-1 Unit', '150.00', payer); const W2 = await invoicedJob(s, fleet, 'BT-S16-1 Other Unit', '70.00');
    const { ctx, q } = await portalPage(s); await stepShot(q, 1);                                                                                                   // step 1
    try { await portalList(q, [W1.number]); await expect(rowOf(q, W1.number), `${W1.number} (billed to the payer) is listed`).toBeVisible(); await stepShot(q, 2);     // step 2
      expect(await rowOf(q, W2.number).count(), `${W2.number} (the Fleet's own) is not listed`).toBe(0);
      await q.getByRole('link', { name: /^Assets$/ }).first().click(); await q.waitForTimeout(5000); expect(norm(await q.locator('main').innerText()), 'the Fleet\'s other unit is not shown').not.toContain('BT-S16-1 Other Unit');
      await portalList(q, [W1.number]); await rowOf(q, W1.number).click(); await q.waitForTimeout(6000); await stepShot(q, 3);                                        // step 3
      const t = norm(await q.locator('main').innerText()); expect(t).toContain('$150.00'); expect(t, 'no "Billed to" line for the payer').not.toMatch(/Billed to/i);
      const pay = q.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).first(); await expect(pay).toBeVisible(); await pay.click(); await q.waitForTimeout(6000); await stepShot(q, 4);  // step 4
      // 15 Dec 2026: the window ("Select a payment method") pre-fills the amount owed (174.04 seen for a $150.00 line, 15 Dec) — so the
      // expected amount is ShopView's own balance for this invoice, read now; a mismatch between the two is still a failure.
      const bal = Number((await view(s, W1.id)).invoice_balance).toFixed(2); const win = q.locator('[role=dialog]:visible').last();
      await expect(win, 'the payment window opens').toContainText(/Select a payment method/i);
      await expect(win.locator('input').first(), `the payment amount is the invoice balance ${bal}`).toHaveValue(new RegExp('^\\$?\\s*' + bal.replace('.', '\\.') + '$'));
    } finally { await ctx.close(); }
  });

  test('10005188 · The payer\'s portal contact pays several invoices, including one for other work @c10005188', async ({ s }) => {
    test.skip(!portalReady(), 'needs BT_PORTAL_EMAIL, BT_PORTAL_PASS and BT_PORTAL_CUSTOMER_ID (a registered portal contact and its customer)');
    const payer = process.env.BT_PORTAL_CUSTOMER_ID!; const fleet = await customer(s, nm('BT-S16-7 Fleet'));
    const W1 = await invoicedJob(s, fleet, 'BT-S16-7 Unit 1', '150.00', payer); const W2 = await invoicedJob(s, payer, 'BT-S16-7 Unit 2', '40.00'); const W3 = await invoicedJob(s, fleet, 'BT-S16-7 Unit 3', '70.00');
    const { ctx, q } = await portalPage(s); await stepShot(q, 1);                                                                                                   // step 1
    try { await portalList(q, [W1.number, W2.number]); const { boxed } = await tickAll(q); await stepShot(q, 2);                                                   // step 2
      // TRAP: the reused contact's customer has older unpaid invoices too, so the bar's total is not asserted — each row's box is.
      expect(boxed.some((r) => r.includes(W1.number)), `${W1.number} ($150.00, billed to the payer) can be included`).toBe(true);
      expect(boxed.some((r) => r.includes(W2.number)), `${W2.number} ($40.00, its own) can be included`).toBe(true);
      expect(await rowOf(q, W3.number).count(), `${W3.number} ($70.00, the Fleet's own) is not offered`).toBe(0);
    } finally { await ctx.close(); }
  });

  test('10000833 · The customer\'s contact sees bill-to invoices read-only and pays only its own @c10000833', async ({ s }) => {
    test.skip(!portalReady(), 'needs BT_PORTAL_EMAIL, BT_PORTAL_PASS and BT_PORTAL_CUSTOMER_ID (a registered portal contact and its customer)');
    const fleet = process.env.BT_PORTAL_CUSTOMER_ID!; const LONG = `BT-S16-2NorthernPlainsHeavyTruckandTrailerRepairServicesWest${STAMP}`, SYM = nm("BT-S16-2 A&B O'Neil <Parts> & Sons");
    const p1 = await customer(s, LONG), p2 = await customer(s, SYM);
    const W1 = await invoicedJob(s, fleet, 'BT-S16-2 Unit 1', '150.00', p1), W2 = await invoicedJob(s, fleet, 'BT-S16-2 Unit 2', '90.00', p2), W3 = await invoicedJob(s, fleet, 'BT-S16-2 Unit 3', '60.00');
    const { ctx, q } = await portalPage(s); await stepShot(q, 1);                                                                                                   // step 1
    try { for (const [W, who] of [[W1, LONG], [W2, SYM]] as const) { await portalList(q, [W.number]); await rowOf(q, W.number).click(); await q.waitForTimeout(6000);   // steps 2, 3
        const line = q.locator('main').getByText(/^\s*Billed to/).first(); await expect(line, `"Billed to ${who}"`).toContainText(who);
        expect(await q.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).count(), 'no Pay button: read-only').toBe(0);
        if (who === LONG) { const fit = await line.evaluate((el: Element) => { const r = el.getBoundingClientRect(); const m = (document.querySelector('main') || document.body).getBoundingClientRect(); return r.right <= Math.min(innerWidth, m.right) + 1 && document.documentElement.scrollWidth <= innerWidth + 1; });
          expect(fit, 'the long name stays inside the invoice, nothing past the edge').toBe(true); } }
      await portalList(q, [W1.number, W2.number, W3.number]); const { boxed } = await tickAll(q); await stepShot(q, 4);                                             // step 4
      expect(boxed.some((r) => r.includes(W3.number)), `${W3.number} ($60.00, its own) can be included`).toBe(true);
      expect(boxed.some((r) => r.includes(W1.number) || r.includes(W2.number)), 'the invoices billed to others cannot be included').toBe(false);
    } finally { await ctx.close(); }
  });

  test('10006519 · Portal invoice hides deposit reference and memo from all; admins see them @c10006519', async ({ s, page }) => {
    test.skip(!portalReady() || !portal2Ready(), 'needs two registered portal contacts of two customers: BT_PORTAL_* (the work customer) and BT_PORTAL2_* (the Bill To)');
    const fleet = process.env.BT_PORTAL_CUSTOMER_ID!, payer = process.env.BT_PORTAL2_CUSTOMER_ID!; const REF = `CHK-${STAMP}`, MEMO = `ZZ deposit memo ${STAMP}`;
    const W = await workOrder(s, fleet, 'BT-S16-11 Unit'); await billTo(s, W.id, payer); await approve(s, W.id);
    expect((await call(s, '/api/deposits', { workOrderId: W.id, amount: 20, paymentMethod: 'CHECK', depositDate: new Date().toISOString(), referenceNumber: REF, memo: MEMO })).status, 'the $20.00 check deposit is recorded').toBeLessThan(300);
    await makeComplete(s, W.id); await invoiceWO(s, W.id);
    for (const who of [2, 1] as const) { const { ctx, q } = await portalPage(s, who); await stepShot(page, 1);                                                        // step 1 (payer), step 2 (work customer)
      try { await portalList(q, [W.number]); await rowOf(q, W.number).click(); await q.waitForTimeout(6000); const d = q.getByText(/Deposits applied/).first(); await expect(d, 'the deposit shows on the invoice').toBeVisible(); await d.click().catch(() => {}); await q.waitForTimeout(2500);
        const t = norm(await q.locator('body').innerText()); expect(t).toContain('20.00'); expect(t, 'no reference number').not.toContain(REF); expect(t, 'no memo').not.toContain(MEMO);
        if (who === 1) expect(await q.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).count(), 'read-only for the work customer').toBe(0);
      } finally { await ctx.close(); } }
    const np = await adminPortal(page); await np.goto(new URL('/deposits', np.url()).href); await np.waitForTimeout(6000); await stepShot(page, 3);                    // step 3
    const qbox = np.locator('main input:visible').first(); await qbox.click(); await qbox.pressSequentially(W.number, { delay: 40 }); await np.waitForTimeout(5000);
    await np.locator('tr').filter({ hasText: W.number }).first().click(); await np.waitForTimeout(6000);
    const t = norm(await np.locator('body').innerText()); expect(t, 'the deposit\'s own page shows the reference').toContain(REF); expect(t, 'and the memo').toContain(MEMO);
  });

  test('10000837 · A deposit link paid after the Bill To changed is refused and records nothing @c10000837', async ({ s, page }) => {
    const F = await customer(s, nm('BT-S16-4 Fleet')), P1 = nm('BT-S16-4 Payer'), P2 = nm('BT-S16-4 New Payer'); const p1 = await customer(s, P1); await customer(s, P2);
    const W = await workOrder(s, F, 'BT-S16-4 Unit'); await billTo(s, W.id, p1); await approve(s, W.id);
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText()), 'step 1: no deposit').not.toMatch(/DEP-\d+/);
    const np = await collectInPortal(page, W.id); await stepShot(page, 2);                                                                                              // step 2
    await page.bringToFront(); await changeBillTo(page, W.id, P2); await stepShot(page, 3);                                                                            // steps 3-5
    await np.bringToFront(); await np.getByRole('button', { name: 'Continue online' }).click(); await np.waitForTimeout(6000); await stepShot(np, 6);                 // step 6
    // 16 Dec 2026 (Staging portal): a card fee is added on top — "Total charge $26.13" for the $25.00 deposit (4.5%); the DEPOSIT amount is what the case states.
    await expect(np.locator('body'), 'the deposit is for $25.00').toContainText('25.00'); console.log('total charge line:', norm(await np.getByText(/Total charge/).first().locator('xpath=..').innerText().catch(() => '')));
    const ct = np.getByRole('button', { name: /Continue to checkout/i }).first(); await ct.click(); await np.waitForTimeout(10_000); await stepShot(np, 7);          // step 7
    // The portal refuses BEFORE the card page (DepositBillToService::assertStillBilledTo) — nothing can be charged; either place counts as the refusal.
    const pages = page.context().pages(); const q = pages[pages.length - 1];
    await expect(q.getByText('This work order is now billed to another customer. Contact the shop.').first(), 'the refusal message').toBeVisible();
    expect(q.url(), 'no payment confirmation / no checkout').not.toMatch(/checkout\.stripe\.com|success/);
    await openFinance(page, W.id); const t = norm(await page.locator('main').innerText()); expect(t, 'step 8: no $25.00 deposit').not.toMatch(/DEP-\d+/);
    expect(t, 'positive control: the Finance tab loaded').toMatch(/Add Deposit|Create Invoice/);
  });

  test('10006520 · A card reader deposit after the Bill To changed is charged, then refunded @c10006520', async ({ s, page }) => {
    // HOW THE WINDOW IS MADE: the reader simulator presents the card the instant "Send to Terminal" is pressed, and the portal checks the Bill To at that
    // moment. The PRD's accepted window (S16-E1) is the few seconds between that check and the charge, so the test HOLDS the portal's own capture call
    // (POST /terminal/payments/capture) while the Bill To changes, then lets it through unchanged — standing in for a customer slow to tap. Nothing is forged.
    // Step 6 (refund emails) is checked by hand: it needs a real mailbox, and the shop's copy needs Payment Notifications switched on.
    const F = await customer(s, nm('BT-S16-12 Fleet')), P1 = nm('BT-S16-12 Payer'), P2 = nm('BT-S16-12 New Payer'); const p1 = await customer(s, P1); await customer(s, P2);
    // 17 Dec 2026 (Staging): with BT_MAILBASE set, "BT-S16-12 Fleet" gets the readable contact the precondition asks for (step 6 is still read by hand).
    const mb12 = process.env.BT_MAILBASE; if (mb12) { const api = await import('../fixtures/api.js'); const [u, d] = mb12.split('@'); await api.contact(s, F, 'BT-S16-12 Fleet', 'Contact', { email: `${u}+${process.env.BT_TAG12 || 'btstg1217f12'}@${d}` }); }
    const W = await workOrder(s, F, 'BT-S16-12 Unit'); await billTo(s, W.id, p1); await approve(s, W.id); console.log('10006520 work order', W.number, new Date().toISOString());
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText()), 'step 1: no deposit').not.toMatch(/DEP-\d+/);
    const np = await collectInPortal(page, W.id); await np.setViewportSize({ width: 1440, height: 900 }); await stepShot(page, 2);                                     // step 2
    const term = np.getByRole('button', { name: 'Charge on terminal' }); await expect(term, 'the location has a card reader (portal → Settings: Point of Sale)').toBeVisible(); await term.click(); await np.waitForTimeout(4000);
    await np.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last().click(); await np.waitForTimeout(5000);
    await np.locator('button:visible').filter({ hasText: /Select test card|\d{4} \d{4}/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(/^\s*4242 4242 4242 4242/).last().click(); await np.waitForTimeout(1200);
    const send = np.getByRole('button', { name: 'Send to Terminal' }); if (!(await send.isEnabled())) { await np.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(new RegExp(process.env.BT_READER || 'simulated reader')).last().click(); await np.waitForTimeout(2000); }
    await np.screenshot({ path: test.info().outputPath('step-2b-reader-ready.png') });                                                                            // step 2: reader + amount
    let release!: () => void; const gate = new Promise<void>((r) => (release = r)); let held = false;
    await np.route('**/terminal/payments/capture', async (route) => { held = true; await gate; await route.continue(); });
    await send.click(); for (let t = 0; t < 60 && !held; t++) await np.waitForTimeout(1000); await np.screenshot({ path: test.info().outputPath('step-2c-card-read.png') }); expect(held, 'the card was read and the charge reached its last step').toBe(true);
    await page.bringToFront(); await changeBillTo(page, W.id, P2); await stepShot(page, 3);                                                                            // step 3
    release(); await np.bringToFront(); await np.waitForTimeout(25_000); await stepShot(page, 4);                                                                     // step 4
    await openFinance(page, W.id); expect(norm(await page.locator('main').innerText()), 'step 5: no deposit is recorded').not.toMatch(/DEP-\d+/); await page.screenshot({ path: test.info().outputPath('step-5a-finance-no-deposit.png') });
    let row = ''; for (let t = 0; t < 6 && !/Refunded/.test(row); t++) { await np.goto(new URL('/payments', np.url()).href); await np.waitForTimeout(6000); row = norm(await np.locator('tr').filter({ hasText: W.number }).first().innerText().catch(() => '')); }
    expect(row, 'step 4-5: the charge shows as refunded in the portal Payments list').toMatch(/Refunded/); console.log('10006520 payments row:', row);
    // 17 Dec 2026 (Staging): the shop adds its card fee on top of the $25.00 deposit, so the GROSS is $26.13 (as 10000837's "Total charge $26.13", 16 Dec);
    // the deposit the case states is $25.00. Accept the deposit alone (QA site) or deposit + 4.5% card fee (Staging), nothing else.
    expect(row, 'gross = the $25.00 deposit, or $25.00 + the shop card fee').toMatch(/\$25\.00|\$26\.13/);
    const r = np.locator('tr').filter({ hasText: W.number.replace(/^S\d+-/, '') }).first(); await r.getByText(/1 refund/).first().click().catch(() => {}); await np.waitForTimeout(2500);
    console.log('10006520 refund detail:', norm(await np.locator('main').innerText()).replace(/.*?1 refund/, '1 refund').slice(0, 600)); await np.screenshot({ path: test.info().outputPath('step-5-refund-detail.png') });
  });

  // 17 Dec 2026 (Staging, one-off, BT_READERREFUND=1): COMPARISON for 10006520 step 6. A normal card-reader deposit (Bill To NOT changed) is taken and then
  // refunded by hand in the portal, so we can see which emails a card-reader refund sends the shop TODAY (PRD v35 S16-E1: the automatic refund "sends the
  // emails a refund of that payment sends today"). Evidence → run62/ev/stg-reader-refund-1217/. The shop mailbox is the Payment Notifications recipient.
  test('comparison · normal card-reader deposit refunded by hand @readerrefund', async ({ s, page }) => {
    test.skip(process.env.BT_READERREFUND !== '1', 'one-off comparison: BT_READERREFUND=1'); test.setTimeout(15 * 60_000);
    const fs = await import('node:fs'); const EV = evDir('stg-reader-refund-1217'); fs.mkdirSync(EV, { recursive: true });
    const log = (m: string) => { const l = `${new Date().toISOString()} ${m}`; fs.appendFileSync(EV + '/log.txt', l + '\n'); console.log(l); }; let n = 0; const shot = async (q: Page, name: string) => { n++; await q.screenshot({ path: `${EV}/${String(n).padStart(2, '0')}-${name}.png` }).catch(() => {}); };
    const FN = nm('BT-RR Fleet'); const F = await customer(s, FN); const W = await workOrder(s, F, 'BT-RR Unit'); await approve(s, W.id); log('work order ' + W.number);
    const np = await collectInPortal(page, W.id); await np.setViewportSize({ width: 2200, height: 900 });
    await np.getByRole('button', { name: 'Charge on terminal' }).click(); await np.waitForTimeout(4000);
    await np.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last().click(); await np.waitForTimeout(5000);
    await np.locator('button:visible').filter({ hasText: /Select test card|\d{4} \d{4}/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(/^\s*4000 0000 0000 0077/).last().click(); /* funds available at once, so the refund balance covers it */ await np.waitForTimeout(1200);
    const send = np.getByRole('button', { name: 'Send to Terminal' }); if (!(await send.isEnabled())) { await np.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(new RegExp(process.env.BT_READER || 'simulated reader')).last().click(); await np.waitForTimeout(2000); }
    await shot(np, 'reader-ready'); await send.click(); log('sent to terminal'); await np.waitForTimeout(25_000); await shot(np, 'after-charge');
    let row = ''; for (let t = 0; t < 6 && !/DEP-\d+/.test(row); t++) { await np.goto(new URL('/payments', np.url()).href); await np.waitForTimeout(6000); row = norm(await np.locator('tr').filter({ hasText: FN }).first().innerText().catch(() => '')); }
    log('deposit row: ' + row); await shot(np, 'payments-deposit'); const dep = (row.match(/DEP-\d+/) || [])[0]; expect(dep, 'a recorded card-reader deposit (DEP-…) is listed').toBeTruthy();
    log('refunding ' + dep + ' by hand at ' + new Date().toISOString()); await refundInPortal(s, page, dep!, EV, log, shot);
  });

  // ---- 16 Dec 2026: the three S16-E1/E2 refund cases added to run 62 on 15 Dec (C10006526, C10006527, C10006528). Gated: they run only with BT_NEW1216=1,
  // because each one takes a real (test-mode) payment and the mailbox half (who got which email) is read afterwards by hand in Gmail.
  // BT_EV1216 = folder for the step pictures (marks.json in the annotate.py shape, DPR 2 → run with BT_DPR=2). BT_MAILBASE = the readable mailbox whose
  // plus-addresses the Fleet contacts get (never committed). Source of every expected result: Bill To PRD v35 (Confluence 1003585538) S16-E1 / S16-E2 + G3.
  // HOW "DO NOT TAP THE CARD YET" IS MADE (C10006527/28): the reader simulator would present the card the instant the reader is asked for it. The test wraps
  // the Stripe Terminal SDK in this browser only (addInitScript): collectPaymentMethod — "wait for the card" — is held until the test "taps", so the portal
  // really shows "Waiting for card..." while the Bill To changes. Nothing on the server is touched or forged; the card is only presented later.
  // C10006528's Interac card: the portal's simulator list has no Interac card, so the same wrapper adds Stripe's own simulator setting for an Interac
  // card (the SDK's SimulatorConfiguration paymentMethodType 'interac_present' + Interac test card 4506 4450 0693 1933) to the simulator configuration the portal already sends.
  const new1216 = () => process.env.BT_NEW1216 === '1';
  const EVD = () => (process.env.BT_EV1216 || evDir('ev1216')) + '/';
  function ev(item: string) { const dir = EVD() + item + '/'; fsm.mkdirSync(dir, { recursive: true }); let n = 0; const marks: any[] = []; const facts: any = { item, t0: new Date().toISOString() };
    const box = async (l: any) => { try { const b = await l.first().boundingBox({ timeout: 3000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
    const shot = async (q: Page, tag: string, title: string, m: { loc: any; kind?: string; text: string }[] = [], full = false) => { await q.waitForTimeout(700); n++; const f = `${dir}Screenshot-${n}-${tag}.png`; const mk: any[] = [];
      for (const x of m) { const b = await box(x.loc); mk.push({ b, kind: x.kind || 'good', text: x.text, missing: !b }); } await q.screenshot({ path: f, fullPage: full }); marks.push({ n, file: f, tag, title, marks: mk });
      fsm.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
    const save = () => fsm.writeFileSync(dir + 'facts.json', JSON.stringify(facts, null, 1)); return { shot, facts, save, dir }; }
  const HOOK = () => { /* runs in every page of the context, before the page's own scripts */
    const w: any = window; if (w.__btHook) return; w.__btHook = 1; let real: any;
    const wrapTerm = (t: any) => new Proxy(t, { get(o: any, k: any) {
      if (k === 'collectPaymentMethod') return async (...a: any[]) => { w.__collectStarted = new Date().toISOString(); if (w.__holdTap) await new Promise((r) => (w.__tap = r)); w.__tapped = new Date().toISOString(); return o.collectPaymentMethod(...a); };
      if (k === 'setSimulatorConfiguration') return async (c: any) => { const extra = w.__simCfg; if (!extra) return o.setSimulatorConfiguration(c);
        for (const v of [{ ...c, ...extra }, { ...c, paymentMethodType: extra.paymentMethodType }, { ...c, testCardNumber: extra.testCardNumber }]) { try { const r = await o.setSimulatorConfiguration(v); w.__simApplied = v; return r; } catch (e: any) { w.__simErr = String(e?.message || e); } } return o.setSimulatorConfiguration(c); };
      const v = o[k]; return typeof v === 'function' ? v.bind(o) : v; } });
    Object.defineProperty(w, 'StripeTerminal', { configurable: true, get() { return real; }, set(v: any) { real = v && v.create ? new Proxy(v, { get(o: any, k: any) { if (k === 'create') return (opts: any) => { const t = wrapTerm(o.create(opts)); w.__term = 1; return t; }; const x = o[k]; return typeof x === 'function' ? x.bind(o) : x; } }) : v; } });
  };
  async function seed1216(s: any, k: string, contactTag: string | null, portalAccess: boolean) { const api = await import('../fixtures/api.js');
    const F = nm(`BT-S16-${k} Fleet`), P1 = nm(`BT-S16-${k} Payer`), P2 = nm(`BT-S16-${k} New Payer`); const f = await customer(s, F); const p1 = await customer(s, P1); await customer(s, P2);
    let contactName = null as string | null; const mb = process.env.BT_MAILBASE; if (contactTag && mb) { const [u, d] = mb.split('@'); contactName = `BT-S16-${k} Fleet Contact`;
      await api.contact(s, f, `BT-S16-${k} Fleet`, 'Contact', { email: `${u}+${contactTag}@${d}`, ...(portalAccess ? { has_portal_access: true } : {}) }); }
    const W = await workOrder(s, f, `BT-S16-${k} Unit`); await billTo(s, W.id, p1); await approve(s, W.id); return { F, P1, P2, f, p1, W, contactName }; }
  const BTF = (page: Page) => page.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
  async function portalPayRow(np: Page, number: string, want: RegExp, tries = 8) { let row = ''; for (let t = 0; t < tries && !want.test(row); t++) { await np.goto(new URL('/payments', np.url()).href); await np.waitForTimeout(7000);
      const box = np.locator('input[type=search], input[placeholder*="Search" i]').first(); if (await box.count()) { await box.fill(number.replace(/^S12289-/, '')); await np.waitForTimeout(4000); }
      row = norm(await np.locator('tr').filter({ hasText: number.replace(/^S12289-/, '') }).first().innerText().catch(() => '')); } return row; }

  test('10006526 · An online deposit refunded after the Bill To changed emails only the shop @c10006526', async ({ s, page }) => {
    test.skip(!new1216(), 'takes a real test-mode payment; mailbox half read by hand: BT_NEW1216=1'); test.setTimeout(15 * 60_000);
    const E = ev('10006526'); const D = await seed1216(s, '14', process.env.BT_TAG1 || 'bt1216s1614fleet', true); Object.assign(E.facts, { wo: D.W.number, woId: D.W.id, payer: D.P1, newPayer: D.P2, fleet: D.F }); E.save();
    await openFinance(page, D.W.id); expect(norm(await page.locator('main').innerText()), 'step 1: no deposit').not.toMatch(/DEP-\d+/);
    await E.shot(page, 'finance', `Step 1: work order ${D.W.number}, Finance tab - no deposit yet`, [{ loc: page.locator('button:visible').filter({ hasText: /Add Deposit/ }), text: 'No deposit on this work order yet' }]);
    await page.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await page.waitForTimeout(2500); const dlg = page.locator('.q-dialog:visible').last();
    await E.shot(page, 'create-deposit', 'Step 2: the "Create Deposit" window opens', [{ loc: dlg.getByText(/Create Deposit/).first(), text: '"Create Deposit" window' }]);
    await dlg.locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await page.waitForTimeout(800);
    await E.shot(page, 'amount', 'Step 3: Deposit Amount 25.00', [{ loc: dlg.locator('input[aria-label="Deposit Amount"]'), text: 'Deposit Amount: $25.00' }]);
    const btn = page.getByRole('button', { name: 'Collect In Portal' }).first(); expect(await btn.isEnabled(), 'Collect In Portal is enabled').toBe(true);
    const pop = page.context().waitForEvent('page', { timeout: 30_000 }); await btn.click(); const np = await pop; await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000); await np.setViewportSize({ width: 1440, height: 900 });
    await expect(np.getByText('Collect a deposit').first()).toBeVisible(); E.facts.s4 = norm(await np.locator('body').innerText()).slice(-700);
    await E.shot(np, 'collect', `Step 4: the portal's "Collect a deposit" window for ${D.W.number}`, [{ loc: np.getByText('Collect a deposit').first(), text: '"Collect a deposit" window' }, { loc: np.getByText(/Billed to/i).first(), text: `Billed to ${D.P1}` }]);
    await np.getByRole('button', { name: 'Continue online' }).click(); await np.waitForTimeout(6000);
    const ct = np.getByRole('button', { name: /Continue to checkout/i }).or(np.getByRole('link', { name: /Continue to checkout/i })).first();
    await E.shot(np, 'continue', 'Step 5: "Continue to checkout" shows', [{ loc: ct, text: '"Continue to checkout" button' }]); await ct.click(); await np.waitForTimeout(12000);
    const pages = page.context().pages(); const q = pages[pages.length - 1]; await q.setViewportSize({ width: 1440, height: 900 }); expect(q.url(), 'Stripe checkout').toMatch(/checkout\.stripe\.com/); E.facts.checkout = q.url().slice(0, 60);
    await E.shot(q, 'checkout', 'Step 6: the checkout for $25.00, marked "Sandbox"', [{ loc: q.getByText(/Sandbox/i).first(), text: 'Marked "Sandbox" (test checkout)' }, { loc: q.getByText(/CA\$25\.00|\$25\.00/).first(), text: '$25.00' }]);
    await typeIn(q, '#cardNumber, input[name="number"], input[autocomplete="cc-number"]', '4000002760003184');
    await typeIn(q, '#cardExpiry, input[name="expiry"], input[autocomplete="cc-exp"]', '1234'); await typeIn(q, '#cardCvc, input[name="cvc"], input[autocomplete="cc-csc"]', '123');
    await typeIn(q, '#billingName, input[name="billingName"], input[autocomplete="cc-name"], input[name="name"]', 'ZZ Test Payer');
    if (await field(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]')) await typeIn(q, '#billingPostalCode, input[name="postalCode"], input[autocomplete="postal-code"]', '12345');
    await E.shot(q, 'card', 'Step 7: the card form filled in (the test card that asks for authentication)', [{ loc: q.locator('#cardNumber, input[name="number"]'), text: 'Test card 4000 0027 6000 3184' }]);
    let pb = null as any; for (let t = 0; t < 15 && !pb; t++) { for (const fr of q.frames()) { const l = fr.getByRole('button', { name: /^\s*Pay\s*$/ }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) { pb = l; break; } } if (!pb) await q.waitForTimeout(1000); }
    expect(pb, 'the Pay button').toBeTruthy(); await pb.click(); E.facts.payClicked = new Date().toISOString();
    let done = null as any; const findBtn = async (re: RegExp) => { for (const fr of q.frames()) { const l = fr.getByRole('button', { name: re }).first(); if (await l.count().catch(() => 0) && await l.isVisible().catch(() => false)) return l; } return null; };
    for (let t = 0; t < 45 && !done; t++) { await q.waitForTimeout(1500); const cap = await q.locator('iframe[src*="hcaptcha"][style*="visibility: visible"], iframe[title*="challenge" i]').count(); expect(cap, 'a CAPTCHA showed — stopped (never bypassed)').toBe(0); done = await findBtn(/^\s*complete\s*$/i);
      // 16 Dec rerun: Stripe sometimes shows a longer layout (an Email box above the card) and the first Pay click is lost — press Pay again once if nothing opened
      // 20 Dec final pass: twice in one night the first Pay click was ignored with the card form filled and nothing opening — press Pay again at ~9 s, ~21 s and ~33 s
      if (!done && (t === 6 || t === 14 || t === 22) && /checkout\.stripe\.com/.test(q.url())) await pb.click().catch(() => {}); }
    expect(done, 'step 8: the "3D Secure 2 Test Page" window with COMPLETE').toBeTruthy(); const fail = await findBtn(/^\s*fail\s*$/i);
    E.facts.s8url = q.url().slice(0, 40); await E.shot(q, '3ds', 'Step 8: the "3D Secure 2 Test Page" window - the payment has not gone through yet', [{ loc: done, text: '"COMPLETE"' }, ...(fail ? [{ loc: fail, text: '"FAIL"' }] : [])]);
    await page.bringToFront(); const { openJob } = await import('../fixtures/ui.js'); await openJob(page, D.W.id); await page.waitForTimeout(2500); E.facts.s9 = norm(await BTF(page).innerText().catch(() => ''));
    await E.shot(page, 'wo-billto', `Step 9: work order ${D.W.number} - Bill To "${D.P1}"`, [{ loc: BTF(page), text: `Bill To: ${D.P1}` }]);
    await changeBillTo(page, D.W.id, D.P2); await page.waitForTimeout(2500); E.facts.s10 = norm(await BTF(page).innerText().catch(() => '')); E.facts.s10locked = await page.locator('[data-test-id=button_bill_to_locked]').count();
    E.facts.billToChangedAt = new Date().toISOString(); await E.shot(page, 'billto-changed', `Step 10: Bill To now "${D.P2}" - not locked (no deposit yet)`, [{ loc: BTF(page), text: `Bill To: ${D.P2} (still editable)` }]);
    expect(E.facts.s10, 'step 10').toContain(D.P2); expect(E.facts.s10locked, 'step 10: not locked').toBe(0); E.save();
    await q.bringToFront(); const done2 = (await findBtn(/^\s*complete\s*$/i)) || done; await done2.click(); E.facts.completeAt = new Date().toISOString();
    for (let t = 0; t < 40; t++) { await q.waitForTimeout(1500); if (!/checkout\.stripe\.com/.test(q.url())) break; } await q.waitForTimeout(8000);
    E.facts.s11url = q.url().replace(/\?.*$/, ''); E.facts.s11 = norm(await q.locator('body').innerText().catch(() => '')).slice(0, 1500); E.save();
    const msg = q.getByText('This work order is now billed to another customer. Contact the shop.').first();
    // the checkout ran in the portal tab itself, so read the message BEFORE that tab moves to Payments (first run 16 Dec read it after and failed itself).
    // 20 Dec final pass: wait for the message FIRST, then take the picture — the portal shows "Payment Received — Recording the Deposit" for a few
    // seconds before the message, and the picture taken first showed only that.
    await expect(msg, 'step 11: the G3 message').toBeVisible({ timeout: 60_000 });
    await E.shot(q, 'after-complete', 'Step 11: what the portal shows after the payment goes through', [{ loc: msg, text: 'The portal\'s message' }]);
    const row = await portalPayRow(np, D.W.number, /Refunded/); E.facts.s11pay = row; E.save();
    await E.shot(np, 'portal-payments', "Step 11: the portal's Payments list - the $25.00 payment", [{ loc: np.locator('tr').filter({ hasText: D.W.number.replace(/^S12289-/, '') }).first(), text: `The $25.00 payment for ${D.W.number}` }]);
    await page.bringToFront(); await openFinance(page, D.W.id); const fin = norm(await page.locator('main').innerText()); E.facts.s12 = fin.slice(0, 900); E.facts.s12deps = fin.match(/DEP-\d+/g) || []; E.facts.t1 = new Date().toISOString();
    E.facts.version = await page.locator('meta[name=app-version]').getAttribute('content').catch(() => null); E.save();
    await E.shot(page, 'finance-after', `Step 12: work order ${D.W.number}, Finance tab after the payment`, [{ loc: page.locator('button:visible').filter({ hasText: /Add Deposit/ }), text: 'No $25.00 deposit recorded' }]);
    expect(fin, 'positive control: the Finance tab loaded').toMatch(/Add Deposit|Create Invoice/); expect(E.facts.s12deps, 'step 12: no deposit recorded').toHaveLength(0);
    expect(row, 'step 11: the payment was refunded').toMatch(/Refunded/);
  });

  async function readerDeposit(s: any, page: Page, E: any, D: any, interac: boolean) {
    await page.context().addInitScript(HOOK);
    await openFinance(page, D.W.id); expect(norm(await page.locator('main').innerText()), 'step 1: no deposit').not.toMatch(/DEP-\d+/);
    await E.shot(page, 'finance', `Step 1: work order ${D.W.number}, Finance tab - no deposit yet`, [{ loc: page.locator('button:visible').filter({ hasText: /Add Deposit/ }), text: 'No deposit on this work order yet' }, { loc: BTF(page), text: `Bill To: ${D.P1}` }]);
    const np = await collectInPortal(page, D.W.id); await np.setViewportSize({ width: 1440, height: 900 });
    const term = np.getByRole('button', { name: 'Charge on terminal' }); await expect(term, 'the location has a card reader').toBeVisible(); await term.click(); await np.waitForTimeout(4000);
    await np.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last().click(); await np.waitForTimeout(6000);
    if (interac) await np.evaluate(() => { (window as any).__simCfg = { paymentMethodType: 'interac_present', testCardNumber: '4506445006931933' }; });
    await np.locator('button:visible').filter({ hasText: /Select test card|\d{4} \d{4}/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(/^\s*4242 4242 4242 4242/).last().click(); await np.waitForTimeout(1500);
    const send = np.getByRole('button', { name: 'Send to Terminal' }); if (!(await send.isEnabled())) { await np.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(new RegExp(process.env.BT_READER || 'simulated reader')).last().click(); await np.waitForTimeout(2000); }
    E.facts.hooked = await np.evaluate(() => !!(window as any).__term); expect(E.facts.hooked, 'the card-tap hold is in place (Stripe Terminal loaded through the hook)').toBe(true);
    await np.evaluate(() => { (window as any).__holdTap = true; }); await send.click(); E.facts.sentAt = new Date().toISOString();
    for (let t = 0; t < 40 && !(await np.evaluate(() => (window as any).__collectStarted)); t++) await np.waitForTimeout(1000);
    await np.waitForTimeout(2500); E.facts.s2 = norm(await np.locator('body').innerText()).slice(-500); E.facts.simApplied = await np.evaluate(() => (window as any).__simApplied || null); E.facts.simErr = await np.evaluate(() => (window as any).__simErr || null); E.save();
    expect(E.facts.s2, 'step 2: the reader waits for the card').toMatch(/Waiting for card/);
    await E.shot(np, 'waiting', 'Step 2: the $25.00 deposit is on the reader - "Waiting for card..." (card not tapped yet)', [{ loc: np.getByText(/Waiting for card/).first(), text: 'The reader waits for the card' }]);
    await page.bringToFront(); await changeBillTo(page, D.W.id, D.P2); await page.waitForTimeout(2500); E.facts.s3 = norm(await BTF(page).innerText().catch(() => '')); E.facts.billToChangedAt = new Date().toISOString();
    await E.shot(page, 'billto-changed', `Step 3: in the shop's tab, Bill To changed to "${D.P2}"`, [{ loc: BTF(page), text: `Bill To: ${D.P2}` }]); expect(E.facts.s3, 'step 3').toContain(D.P2); E.save();
    await np.bringToFront(); E.facts.tapAt = new Date().toISOString(); await np.evaluate(() => (window as any).__tap && (window as any).__tap()); await np.waitForTimeout(30_000);
    E.facts.s4 = norm(await np.locator('body').innerText()).slice(-900); E.save();
    await E.shot(np, 'tapped', 'Step 4: after the card is tapped', [{ loc: np.getByText(/billed to another customer|success|captured|refund|declin|fail|error/i).last(), text: 'What the portal shows after the tap' }]);
    await page.bringToFront(); await openFinance(page, D.W.id); const fin = norm(await page.locator('main').innerText()); E.facts.s5fin = fin.slice(0, 900); E.facts.s5deps = fin.match(/DEP-\d+/g) || [];
    E.facts.version = await page.locator('meta[name=app-version]').getAttribute('content').catch(() => null); E.save();
    await E.shot(page, 'finance-after', `Step 5: work order ${D.W.number}, Finance tab after the tap`, [{ loc: page.locator('button:visible').filter({ hasText: /Add Deposit/ }), text: 'No deposit recorded' }]);
    expect(fin, 'positive control: the Finance tab loaded').toMatch(/Add Deposit|Create Invoice/);
    return np; }

  test('10006527 · A card reader deposit refunded after the Bill To changed emails only the shop @c10006527', async ({ s, page }) => {
    test.skip(!new1216(), 'takes a real test-mode payment; mailbox half read by hand: BT_NEW1216=1'); test.setTimeout(15 * 60_000);
    const E = ev('10006527'); const D = await seed1216(s, '15', process.env.BT_TAG2 || 'bt1216s1615fleet', false); Object.assign(E.facts, { wo: D.W.number, woId: D.W.id, payer: D.P1, newPayer: D.P2, fleet: D.F }); E.save();
    const np = await readerDeposit(s, page, E, D, false);
    const row = await portalPayRow(np, D.W.number, /Refunded/); E.facts.s5pay = row; E.facts.t1 = new Date().toISOString(); E.save();
    await E.shot(np, 'portal-payments', "Step 5: the shop's Payments list (portal) - the $25.00 card payment", [{ loc: np.locator('tr').filter({ hasText: D.W.number.replace(/^S12289-/, '') }).first(), text: `The $25.00 card payment for ${D.W.number}` }]);
    expect(E.facts.s5deps, 'step 5: no deposit recorded').toHaveLength(0); expect(row, 'step 4-5: the charge shows as refunded').toMatch(/Refunded/);
  });

  test('10006528 · A card reader deposit that can only be refunded in person stays refundable @c10006528', async ({ s, page }) => {
    test.skip(!new1216(), 'takes a real test-mode payment: BT_NEW1216=1'); test.setTimeout(15 * 60_000);
    const E = ev('10006528'); const D = await seed1216(s, '16', null, false); Object.assign(E.facts, { wo: D.W.number, woId: D.W.id, payer: D.P1, newPayer: D.P2, fleet: D.F }); E.save();
    const np = await readerDeposit(s, page, E, D, true);
    const row = await portalPayRow(np, D.W.number, /Succeeded|Refund this Interac|Refunded|Failed/); E.facts.s5pay = row; E.facts.t1 = new Date().toISOString(); E.save();
    const r = np.locator('tr').filter({ hasText: D.W.number.replace(/^S12289-/, '') }).first();
    await E.shot(np, 'portal-payments', "Step 5: the shop's Payments list (portal) - the $25.00 deposit", [{ loc: r, text: `The $25.00 deposit for ${D.W.number}` }, { loc: r.locator('button').last(), text: 'Refund action' }]);
    E.facts.s5buttons = (await r.locator('button').allInnerTexts().catch(() => [])).map(norm); E.facts.s5title = await r.locator('button').last().getAttribute('title').catch(() => null); E.save();
    expect(E.facts.simApplied, 'the simulator was set to an Interac card').toBeTruthy();
    expect(row, 'step 5: the deposit is not refunded automatically').not.toMatch(/Refunded/);
    await r.locator('svg.text-red-500, [class*="destructive"], [class*="red"]').first().hover().catch(() => {}); await np.waitForTimeout(1200);
    expect(norm(await np.locator('[role=tooltip]').allInnerTexts().then((a) => a.join(' ')).catch(() => '')), 'step 5: the payment says to refund it in person').toContain('Refund this Interac payment in person on the reader.');
    // "refundable": the row's refund action. It is greyed out whenever the TEST account's "Available balance for refunds" is below zero (true on 16 Dec,
    // -$2.36) — then run @c10006528b, which tops the balance up and opens "Issue Refund" for this deposit (Remaining refundable CAD $25.00).
  });

  test('10006528 · read the Payments row afterwards (BT_1216_WO=<work order number>) @c10006528s', async ({ s, page }) => {
    test.skip(!process.env.BT_1216_WO, 'one-off read-back: BT_1216_WO=<work order number>'); test.setTimeout(6 * 60_000);
    const E = ev('10006528-readback'); const num = process.env.BT_1216_WO!.replace(/^S12289-/, ''); const np = await adminPortal(page); await np.setViewportSize({ width: 2200, height: 900 });
    const row = await portalPayRow(np, num, /Deposit/); E.facts.row = row; const r = np.locator('tr').filter({ hasText: num }).first();
    await r.scrollIntoViewIfNeeded(); await np.locator('table').first().evaluate((t: any) => { let e = t; while (e && e.scrollWidth <= e.clientWidth) e = e.parentElement; if (e) e.scrollLeft = 10000; }).catch(() => {});
    const icon = r.locator('svg.text-red-500, [class*="destructive"], [class*="red"]').first(); await icon.hover().catch(() => {}); await np.waitForTimeout(1500);
    E.facts.tooltip = norm(await np.locator('[role=tooltip], [data-radix-popper-content-wrapper], [data-state="delayed-open"], [data-state="instant-open"]').allInnerTexts().then((a) => a.join(' | ')).catch(() => ''));
    E.facts.buttons = await r.locator('button').evaluateAll((bs: any[]) => bs.map((b) => ({ t: (b.innerText || '').trim(), title: b.getAttribute('title'), aria: b.getAttribute('aria-label'), dis: b.disabled })));
    E.save(); await E.shot(np, 'row', `The $25.00 deposit for S12289-${num} in the shop's Payments list`, [{ loc: r, text: `The $25.00 deposit for S12289-${num}` }, { loc: np.locator('[role=tooltip]').first(), text: 'The message on the payment' }]);
    const rb = r.locator('button:not([disabled])').last(); if (await rb.count()) { await rb.click(); await np.waitForTimeout(3000); E.facts.window = norm(await np.locator('[role=dialog], .fixed').filter({ hasText: /Refund/i }).last().innerText().catch(() => '')).slice(0, 600); E.save();
      await E.shot(np, 'refund-window', 'The refund action of that payment opens (not confirmed)', [{ loc: np.getByText(/Issue Refund/i).first(), text: 'The refund window opens' }]); await np.keyboard.press('Escape'); }
  });

  // Rule 157 rung (16 Dec 2026): the refund action of every payment is greyed out while the TEST Stripe account's "Available balance for refunds" is
  // below zero (PaymentActionButtons.vue refundBlockedByBalance — "No balance available to issue a refund"). This puts $25.00 into the AVAILABLE balance
  // with the simulator's 4000 0000 0000 0077 card (a normal terminal deposit on a fresh work order, Bill To unchanged), then re-reads the Interac row.
  test('10006528 · top up the test balance, then read the Payments row (BT_1216_WO) @c10006528b', async ({ s, page }) => {
    test.skip(!process.env.BT_1216_WO, 'one-off: BT_1216_WO=<work order number>'); test.setTimeout(10 * 60_000);
    const E = ev('10006528-topup'); const num = process.env.BT_1216_WO!.replace(/^S12289-/, ''); const D = await seed1216(s, '16b', null, false); E.facts.topupWo = D.W.number;
    const np = await collectInPortal(page, D.W.id); await np.setViewportSize({ width: 2200, height: 900 });
    await np.getByRole('button', { name: 'Charge on terminal' }).click(); await np.waitForTimeout(4000); await np.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last().click(); await np.waitForTimeout(6000);
    await np.locator('button:visible').filter({ hasText: /Select test card|\d{4} \d{4}/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(/^\s*4000 0000 0000 0077/).last().click(); await np.waitForTimeout(1500);
    const send = np.getByRole('button', { name: 'Send to Terminal' }); if (!(await send.isEnabled())) { await np.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click(); await np.waitForTimeout(1500); await np.getByText(/simulated reader/).last().click(); await np.waitForTimeout(2000); }
    await send.click(); await np.waitForTimeout(30_000); E.facts.topup = norm(await np.locator('body').innerText()).slice(-300); E.save();
    const row = await portalPayRow(np, num, /Deposit/); E.facts.row = row; const r = np.locator('tr').filter({ hasText: num }).first(); E.facts.balance = norm(await np.getByText(/Available balance for refunds/).first().innerText().catch(() => ''));
    E.facts.buttons = await r.locator('button').evaluateAll((bs: any[]) => bs.map((b) => ({ t: (b.innerText || '').trim(), dis: b.disabled }))); E.save();
    const act = r.locator('button').last(); await act.hover().catch(() => {}); await np.waitForTimeout(1200); E.facts.actTip = norm(await np.locator('[role=tooltip]').allInnerTexts().then((a) => a.join(' | ')).catch(() => ''));
    await E.shot(np, 'row', `The $25.00 Interac deposit for S12289-${num} in the shop's Payments list`, [{ loc: r.locator('td').nth(1), text: 'Not refunded: the payment still reads Succeeded' }, { loc: act, text: 'Refund action of this payment' }, { loc: np.getByText(/Available balance for refunds/).first(), text: 'Test account balance for refunds' }]);
    if (!(await act.isDisabled())) { await act.click(); await np.waitForTimeout(3000); E.facts.window = norm(await np.locator('body').innerText()).match(/Issue Refund.{0,400}/)?.[0] || ''; E.save();
      await E.shot(np, 'refund-window', `The refund window of the S12289-${num} deposit opens (closed again, nothing refunded)`, [{ loc: np.getByText(/Issue Refund/i).first(), text: '"Issue Refund" window for this payment' }]); await np.keyboard.press('Escape'); await np.waitForTimeout(1500); }
    E.save();
  });
});

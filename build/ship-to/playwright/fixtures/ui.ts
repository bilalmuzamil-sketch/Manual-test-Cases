// ui.ts — Bill To e2e screen helpers, each one taken from the hand-run steps that passed on the QA site (run62/btui.mjs and s01a/s01b.mjs).
import type { Page, Locator } from 'playwright/test';
import { APP } from './boot.js';
import { call } from './api.js';
import type { Session } from './boot.js';
export const norm = (t: string | null | undefined) => (t || '').replace(/\s+/g, ' ').trim();
/** 17 Dec 2026 (hand-over): wait for the screen, not the clock — the card's own "Contacts" counter label is on every customer page (computer and phone),
 *  then up to 3 s of network quiet. Replaces a fixed 3.5 s pause (91 uses). */
export async function settle(page: Page, ms = 3000) { await page.waitForLoadState('networkidle', { timeout: ms }).catch(() => {}); }
/** The app's own "could not load" states (seen on Staging 17 Dec 2026, proof h2: 10000732 "This section could not load…" with a "Reload" button). */
export const loadError = (page: Page) => page.getByText(/This section could not load|Part of the page failed to load/).first();
/** 17 Dec 2026 (hand-over proof h2): Staging sometimes leaves a page half-loaded — a request that never answers (10005341: customer page with no
 *  name, no top menu, empty Payments tab), the app's "This section could not load" screen (10000732), or a work order page that gives up and lands
 *  on the Work Orders list (10000793, trace: work-orders/view never answered at 21:18:26, list at 21:18:55). Open the address, wait for `ready`;
 *  a miss or a load-error screen ⇒ open the SAME address again, at most four more times (the last two after a 20 s pause). A real fault still fails: the fifth miss throws. */
export async function gotoReady(page: Page, url: string, ready: import('playwright/test').Locator, what: string, ms = 30_000) {
  for (let i = 0; ; i++) {
    await page.goto(url, { waitUntil: 'domcontentloaded' });
    const ok = await ready.waitFor({ state: 'visible', timeout: ms }).then(() => true, () => false);
    const err = await loadError(page).isVisible().catch(() => false);
    const onUrl = page.url().includes(url.split('?')[0].replace(/\/$/, '').split('/').pop()!);   // the record id is still in the address
    if (ok && !err && onUrl) return;
    if (i >= 4) { await ready.waitFor({ state: 'visible', timeout: 1_000 }); if (err) throw new Error(`${what}: the app shows "could not load" after 5 tries`); if (!onUrl) throw new Error(`${what}: the app left the page for ${page.url()} after 5 tries`); return; }
    // 18 Dec 2026 (proof h5-10, 10001737): from 22:49:48 to past 22:50:51 UTC NO Staging request got an answer (trace: 64 requests, none answered),
    // so three 30 s tries back to back all landed inside one gap. Tries 4 and 5 come after a 20 s pause, spreading the five tries over ~3.5 min.
    if (i >= 2) await page.waitForTimeout(20_000);
    console.log(`${what}: not loaded (shown=${ok} loadError=${err} url=${page.url()}) — opening it again (${i + 2}/5)`);
  }
}
/** The work order / part sale card is on screen (Bill To field, the phone's details toggle, or the card heading — visible ones only). */
export const jobCard = (page: Page) => woBillTo(page).or(page.locator('[data-test-id=button_toggle_work_order_details]')).or(page.locator('[data-test-id=text_wo_number], main h6')).filter({ visible: true }).first();
/** 17 Dec 2026 (hand-over proof h2, 10005184): a bare page.reload() left the job on its loading spinner past the test's next 20 s check. Every reload in
 *  the tests now goes through here: re-open the same address and wait for the page's own marker (job card · customer tabs · else main content), up
 *  to three opens (gotoReady). */
export async function reloadPage(page: Page) {
  const u = page.url();
  const ready = /\/(workorders|part-sale)\/[0-9a-f-]{36}/.test(u) ? jobCard(page) : /\/customers\/[0-9a-f-]{36}/.test(u) ? page.getByText('Contacts', { exact: true }).first() : page.locator('main').first();
  // Soft on the last try: a reload never failed a test by itself before, so the test's own next check still decides.
  await gotoReady(page, u, ready, `reload ${u.replace(/^https?:\/\/[^/]+/, '')}`).catch((e) => console.log(String(e).split('\n')[0]));
}
export async function openCustomer(page: Page, id: string) {
  await gotoReady(page, `${APP}/customers/${id}`, page.getByText('Contacts', { exact: true }).first(), `openCustomer ${id}`);
  // (h2, 10005341) "Contacts" shows before the customer's data: the tabs get their counts ("Contacts (1)") only once it has loaded. Wait for that
  // too (soft — up to 30 s more; a page without a count simply goes on as before).
  await page.locator('[role=tab], .q-tab').filter({ hasText: /^\s*Contacts\s*\(\d+\)/ }).first().waitFor({ state: 'visible', timeout: 30_000 }).catch(() => {});
  await settle(page);
}
/** Open a work order / part sale page; a job with no lines pops a "New Line" window — closed. */
const autoNewLine = new WeakMap<Page, import('playwright/test').Locator>();
/** Stop openJob()'s automatic closing of the "New Line" window — call it before opening "New Line" on purpose. */
// Closes a "New Line" window reliably: a click while the window is still opening is ignored by the app (18 Dec 2026, 10005940).
export async function closeNewLine(d: Locator) {
  for (let i = 0; i < 4; i++) {
    if (!(await d.isVisible().catch(() => false))) return;
    await new Promise((r) => setTimeout(r, 700));
    await d.locator('[data-test-id=button_close_dialog]').first().click({ timeout: 5_000 }).catch(() => {});
    if (await d.waitFor({ state: 'hidden', timeout: 3_000 }).then(() => true, () => false)) return;
  }
}
export async function stopAutoNewLine(page: Page) { const l = autoNewLine.get(page); if (l) { autoNewLine.delete(page); await page.removeLocatorHandler(l).catch(() => {}); } }
export async function openJob(page: Page, id: string, partSale = false) {

  // 17 Dec 2026 (hand-over): wait for the job card itself (the Bill To field, or the phone's details toggle), then for network quiet, then give the
  // "New Line" window up to 2.5 s to pop on an empty job — replaces a fixed 4 s pause (127 uses).
  // 17 Dec 2026 (hand-over proof h1b, 10000826-829): an Internal or No Charge work order has NO Bill To field by design, so the card's own heading
  // (the work order number, an <h6> in main) also counts as "loaded". A page still on its loading spinner after 30 s is reloaded ONCE (10000786:
  // Staging left the spinner up past 30 s on one visit); a second miss fails the test as before.
  // (fix2, same day) Visible-only: an Internal job keeps a HIDDEN Bill To element earlier in the page, and .first() of the plain union locked onto it.
  // The heading is <h6 data-test-id=text_wo_number> (trace of 10000826 on v26.50.3-d33536d).
  const card = jobCard(page);
  // (h2, same day) the single reload became gotoReady(): up to three opens of the same address, also when the app lands on the list or shows "could not load".
  await gotoReady(page, `${APP}${partSale ? '/parts/part-sale' : '/workorders'}/${id}`, card, `openJob ${id}`);
  // The heading can show before the Bill To field: on a billable job give the field up to 10 s more (an Internal / No Charge job just spends the 10 s).
  await woBillTo(page).or(page.locator('[data-test-id=button_toggle_work_order_details]')).first().waitFor({ state: 'visible', timeout: 10_000 }).catch(() => {});
  await settle(page);
  // 17 Dec 2026 (hand-over proof h1, 10000689): the "New Line" window can pop LATER than any fixed wait and then covers the next click. A locator
  // handler closes it whenever it shows up before this test's next action or assertion. A test that opens "New Line" on purpose calls
  // stopAutoNewLine(page) first.
  await stopAutoNewLine(page); const nl = page.locator('.q-dialog').filter({ hasText: 'New Line' }).filter({ has: page.locator('[data-test-id=button_close_dialog]') });
  // 25 Dec 2026 (QA lead: a new tester must be able to run a test from its text alone): the Ship To runner can ask for "do only what the step says".
  // 'x' = the step says to close the New Line window with its X; 'leave' = it does not, so the window stays and the next click shows the gap. Unset = as before.
  const literal = (globalThis as any).__newLine as 'x' | 'leave' | undefined;
  if (literal) {
    const seen = await nl.first().waitFor({ state: 'visible', timeout: 9000 }).then(() => true, () => false); (globalThis as any).__newLineSeen = seen;
    if (literal === 'x' && seen) { await page.waitForTimeout(900); await closeNewLine(nl.first()); }
    return;
  }
  // 18 Dec 2026 (hand-over Run 4, 10000694 on a phone): the window popped AGAIN after the details toggle, and a once-only handler was already used,
  // so it covered the Authorizer field for 60 s. The handler now closes it every time until stopAutoNewLine(page).
  // 18 Dec 2026 (hand-over Run 4, 10005940): the close click landed ~0.1 s after the window appeared, while it was still sliding in; the app
  // ignored it and the window stayed for 20 s. closeNewLine() lets it finish opening, clicks, and checks it really went (up to 4 tries).
  await page.addLocatorHandler(nl, async (d) => { (globalThis as any).__nlClosed = ((globalThis as any).__nlClosed || 0) + 1; await closeNewLine(d); }); autoNewLine.set(page, nl);
  await page.locator('.q-dialog:visible').first().waitFor({ state: 'visible', timeout: 2500 }).catch(() => {});
  for (let i = 0; i < 2; i++) { const d = page.locator('.q-dialog:visible'); if (await d.count()) { if (/New Line/.test(await d.last().innerText().catch(() => ''))) (globalThis as any).__nlClosed = ((globalThis as any).__nlClosed || 0) + 1; await d.locator('i, button').filter({ hasText: /^close$/ }).first().click({ timeout: 3_000 }).catch(() => {}); await page.waitForTimeout(600); } }   // 23 Dec 2026: 3 s, not the page's 60 s — the handler above may already have closed the window
}
export const dlg = (page: Page) => page.locator('.q-dialog:visible').last();
export const menuItems = (page: Page) => page.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()));
export const bitLine = (page: Page) => page.locator('text=Bill Invoices To').first();
export const changeLink = (page: Page) => page.getByText('Change', { exact: true }).first();
export const paysFor = (page: Page) => page.locator('text=/Pays for/').first();
export const counters = (page: Page) => page.locator('text=/^\\s*(Contacts|Assets)\\s*$/');
export const mainText = async (page: Page) => norm(await page.locator('main').innerText().catch(() => ''));
/** The work order / part sale Customer card's "Bill To" field. */
/** The job's Bill To: the editable field (a q-select <label>) or, once locked (deposit/invoice), the read-only block
 *  [data-test-id=button_bill_to_locked] = <label class=static-field__label>Bill To</label> + <div data-test-id=text_bill_to> name (CSS capitalize —
 *  compare textContent, not innerText). Seen 15 Dec 2026 on v26.50.1-6506083; the bare 'Bill To' label alone carries no name. */
export const woBillTo = (page: Page) => page.locator('label:not(.static-field__label), [data-test-id=button_bill_to_locked]').filter({ hasText: /^\s*Bill To/ }).first();
/** Pick an option in a q-select field (label text), typing first when asked; read back that the field shows it (fails loudly otherwise). */
export async function pick(page: Page, scope: Locator, label: string | RegExp, typed: string | null, option: string | RegExp) {
  const f = scope.locator('label').filter({ hasText: label }).first();
  for (let k = 0; k < 2; k++) {
    await f.click(); await page.waitForTimeout(2000);
    if (typed) { const inp = f.locator('input').first(); if (await inp.count()) { await inp.fill(typed); await page.waitForTimeout(2200); } }
    await page.locator('.q-menu:visible .q-item').filter({ hasText: option }).first().click(); await page.waitForTimeout(1200);
    if (typeof option === 'string' ? (await f.innerText()).includes(option) : option.test(await f.innerText())) return;
  }
  throw new Error(`could not pick ${option} in ${label}: the field reads ${norm(await f.innerText())}`);
}
/** The organization's Counter Sale customer (is_system_default = 1; it may have been renamed). BT_COUNTER_SALE (a name) skips the search.
 *  18 Dec 2026 (hand-over Run 4, 10000638/10005311): the shop's customer list passed 8,000 (every run creates customers) and a scan capped at
 *  80 pages of 100 never reached it. Now: ask the search for "Counter Sale" first (the usual name), then scan every page with no cap. Found once per worker. */
let counterSaleHit: { id: string; name: string } | null = null;
export async function counterSale(s: Session): Promise<{ id: string; name: string }> {
  if (counterSaleHit) return counterSaleHit;
  const want = process.env.BT_COUNTER_SALE;
  const look = async (search: string | null, maxPages: number) => {
    for (let pg = 1; pg <= maxPages; pg++) {
      const r = await call(s, `/api/customers?${search ? 'search=' + encodeURIComponent(search) + '&' : ''}pagination%5BrowsPerPage%5D=100&pagination%5Bpage%5D=${pg}`);
      const rows: any[] = r.j?.data?.collection || []; const hit = rows.find((c) => Number(c.is_system_default) === 1 || (want && c.name === want));
      if (hit) return { id: String(hit.id), name: String(hit.name) }; if (rows.length < 100) return null;
    }
    return null;
  };
  counterSaleHit = (want ? await look(want, 5) : null) || await look('Counter Sale', 5) || await look(null, 100000);
  if (counterSaleHit) return counterSaleHit;
  throw new Error('no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name');
}
/** 18 Dec 2026 (hand-over proof h5-10, 10000780): on Staging "Create Invoice" took 9.3 s to answer, and a fixed 6 s pause then read the work order
 *  as still "Complete". Click it and wait for the app's own invoices/create answer (up to 60 s), then 1.5 s for the screen. No answer at all
 *  (a refused click that sends nothing) falls back to the old 6 s pause, so the test's own check still decides. */
export async function clickCreateInvoice(page: Page, btn: Locator = page.locator('button:visible', { hasText: 'Create Invoice' }).first()) {
  const done = page.waitForResponse((r) => r.url().includes('/api/invoices/create') && r.request().method() === 'POST', { timeout: 60_000 }).catch(() => null);
  await btn.click(); const r = await done; await page.waitForTimeout(r ? 1500 : 6000);
}
/** After "Create Invoice" the app opens "New Customer Payment". NEVER close it: closing it (X / Escape) CANCELS the invoice (L0789, run62/s08d.mjs);
 *  leaving it open and navigating away keeps the invoice (Invoiced, unpaid). So: wait for the invoice, reload, and return to the Finance tab. */
export async function settleAfterCreateInvoice(page: Page) {
  await page.waitForTimeout(2500);
  if (await page.locator('.q-dialog:visible').count()) { await reloadPage(page); await page.waitForTimeout(4500); }
  const fin = page.getByRole('tab', { name: /^\s*Finance/ }).first(); if (await fin.count()) { await fin.click().catch(() => {}); await page.waitForTimeout(4000); }
}
/** Save an Edit Customer / New Customer window. The Address fields are address-search boxes: typing opens a suggestion menu, and the FIRST
 *  Save click only closes that menu (nothing is saved — 08 run 15 Dec 2026). So: blur with Tab, click Save, and click once more if the window
 *  is still open. Not for tests that expect Save to be REFUSED (they read the error toast with the window open). */
export async function saveCustomerWindow(page: Page) {
  await page.keyboard.press('Tab').catch(() => {}); await page.waitForTimeout(600);
  for (let i = 0; i < 2; i++) { const d = page.locator('.q-dialog:visible').last(); if (!(await d.count())) break; await d.getByRole('button', { name: /^\s*save\s*$/i }).last().click().catch(() => {}); await page.waitForTimeout(3500); }
}
/** Hide AccountingHub in THIS test's browser only (L0844): drop "Accounting" from the stored organization_features and from every later write
 *  of it, so the page behaves as for a company without AccountingHub (e.g. the Reverse Warning window "Open Payments"/"Close" opens instead of
 *  "blocked because this transaction is linked to other accounting activity"). Nothing shared changes — never switch the org feature off.
 *  Call BEFORE the first page.goto of the test. */
export async function hideAccountingHub(page: Page) {
  // Staging build v26.50.3-d33536d (17 Dec): the feature list alone no longer stops the invoice menu asking Accounting Hub whether Reverse is
  // blocked, so the same browser-only hide also answers that one question as a company without Accounting Hub would get it (nothing shared changes).
  await page.context().route(/\/api\/accounting-restrictions\//, (r) => r.fulfill({ status: 403, contentType: 'application/json', body: '{"message":"hidden in this test browser"}' }));
  await page.context().addInitScript(() => { try { const k = 'organization_features'; const drop = (a: any[]) => a.filter((x) => String(x?.name || x).toLowerCase() !== 'accounting');
    const v = JSON.parse(localStorage.getItem(k) || '[]'); localStorage.setItem(k, JSON.stringify(drop(Array.isArray(v) ? v : [])));
    const set = Storage.prototype.setItem; Storage.prototype.setItem = function (key: string, val: string) { if (key === k) { try { const a = JSON.parse(val); if (Array.isArray(a)) val = JSON.stringify(drop(a)); } catch (e) { /* keep */ } } return set.call(this, key, val); }; } catch (e) { /* storage blocked */ } });
}
/** Layout check for the "long names stay inside" cases: the texts of leaf elements inside `rows` that run past their OWN row (right or bottom)
 *  or past `bound` (e.g. the window). An element clipped by an ancestor inside the row (overflow hidden / ellipsis) counts as inside, because
 *  that is what the tester sees. Returns [] when everything stays inside. */
export async function overflowing(rows: Locator, bound?: Locator): Promise<string[]> {
  if (!(await rows.count())) throw new Error('overflowing(): no rows matched — the layout check would prove nothing (Rule 104)');
  const b = bound ? await bound.boundingBox() : null;
  return rows.evaluateAll((trs, bb) => trs.flatMap((tr) => { const c = tr.getBoundingClientRect();
    return [...tr.querySelectorAll('*')].filter((el) => !el.children.length && ((el as HTMLElement).innerText || '').trim()).map((el) => {
      let r = el.getBoundingClientRect(); let a = el.parentElement;
      while (a && a !== tr.parentElement) { const st = getComputedStyle(a); if (st.overflow !== 'visible' || st.textOverflow === 'ellipsis') { const ar = a.getBoundingClientRect(); r = { left: Math.max(r.left, ar.left), right: Math.min(r.right, ar.right), top: Math.max(r.top, ar.top), bottom: Math.min(r.bottom, ar.bottom), width: 1, height: 1 } as DOMRect; } a = a.parentElement; }
      const out = r.right > c.right + 1 || r.bottom > c.bottom + 1 || (bb && r.right > bb.x + bb.width + 1);
      return out ? ((el as HTMLElement).innerText || '').trim().slice(0, 60) : null; }).filter(Boolean) as string[]; }), b);
}

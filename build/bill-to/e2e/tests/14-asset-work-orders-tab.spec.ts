// 14 · Asset Work Orders tab - whole history and Customer filter — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10–11 Dec 2026, run62/s14a.mjs, s14b.mjs, seed14.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 14 — quoted in the manual case.
// Route: /customers/vehicle/<asset>/work-orders?companyId=<owner> (the asset's Work Orders tab opened from its owner's customer page).
// Owner change is the app's own route: the new owner adds the existing VIN (moveAsset).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, workOrderAt, moveAsset, billTo, otherWorkplace, call, nm } from '../fixtures/api.js';
import { openCustomer, openJob, woBillTo, norm, overflowing } from '../fixtures/ui.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';

/** 17 Dec 2026 (hand-over proof h2, 10000813): the tab also REMEMBERS the search typed in it — step 3's "S3-" was still in the box at Location B
 *  (numbers there start "SMQ…"), so the list read "No work orders match the search". Clear a remembered search the tester's way (empty the box). */
async function clearSearch(q: Page) { const box = q.locator('main input:visible').first(); if (await box.count() && (await box.inputValue().catch(() => ''))) { await box.fill(''); await q.waitForTimeout(3000); } }
async function tab(q: Page, vehicle: string, owner: string) { await openCustomer(q, owner); await q.goto(`${APP}/customers/vehicle/${vehicle}/work-orders?companyId=${owner}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000); await clearSearch(q);
  // L0813: the tab REMEMBERS the Status filter per user (another test leaves "Imported" ticked → "No work orders match these filters") — untick it the tester's way
  if (/status=[^&]*imported/i.test(q.url()) || /Imported/i.test((await q.locator('main').getByRole('button', { name: /^Status/ }).first().innerText().catch(() => '')) || '')) { await q.locator('main').getByRole('button', { name: /^Status/ }).first().click();   /* the chip reads "Status: …" while a filter is set */ await q.waitForTimeout(1500);
    await q.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first().click(); await q.waitForTimeout(1500); await q.mouse.click(1000, 700); await q.waitForTimeout(3500); } }
const rows = (q: Page) => q.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
const heads = (q: Page) => q.locator('main thead th:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, '').replace(/\s+/g, ' ').trim()));
const chip = (q: Page) => q.locator('main').getByText(/Customer:/).first();
const panel = (q: Page) => q.locator('.q-menu:visible').last();
async function tick(q: Page, name: string) { await panel(q).getByText(name, { exact: true }).first().click(); await q.waitForTimeout(1500); }
async function outside(q: Page) { await q.mouse.click(1000, 700); await q.waitForTimeout(3500); }
async function statusImported(q: Page) { await q.locator('main').getByText(/Status/).first().click(); await q.waitForTimeout(1500); await panel(q).getByText(/^\s*Imported\s*$/).first().click(); await q.waitForTimeout(1500); await outside(q); }
const chipDisabled = (q: Page) => chip(q).evaluate((e) => { let x: HTMLElement | null = e as HTMLElement; for (let i = 0; i < 5 && x; i++) { if (x.getAttribute('aria-disabled') === 'true' || /disabled/.test(x.className)) return true; x = x.parentElement; } return false; });
// 15 Dec 2026: the search box now sits behind a "Search" button and the Customer options are checkboxes (role=checkbox, first = "All customers")
// The buttons carry icon ligatures in their text ("searchSearch", "addNew"), so they are found by accessible name, not by text.
async function toolbarOneLine(q: Page) { const m = q.locator('main'); const ls = [m.getByRole('button', { name: 'Search', exact: true }).or(m.getByRole('textbox', { name: /search/i })).first(),   /* the Search button turns into the box once used */ m.getByRole('button', { name: /^Status/ }).first(), m.getByRole('button', { name: /^Customer:/ }).first(), m.getByRole('button', { name: 'New', exact: true }).first()];
  const ys: number[] = []; for (const l of ls) { const b = await l.boundingBox(); if (b) ys.push(b.y + b.height / 2); } return ys.length === 4 && Math.max(...ys) - Math.min(...ys) < 12; }
/** An asset first owned by `prev` (one work order), then moved to `owner` (one newer work order). */
async function history(s: any, prev: string, owner: string, unit: string, payer?: string) {
  const a = await asset(s, prev, unit); const w1 = await workOrderAt(s, prev, a); const ct = await moveAsset(s, prev, owner, a, unit);
  const w2 = await workOrderAt(s, owner, { contact_id: ct, vehicle_id: a.vehicle_id }); if (payer) await billTo(s, w2.id, payer); return { a, ct, w1, w2 };
}
const row = (q: Page, num: string) => q.locator('main tbody tr:visible').filter({ hasText: num }).first();
async function cell(q: Page, num: string, h: string) { const hs = await heads(q); const i = hs.indexOf(h); return i < 0 ? null : norm(await row(q, num).locator('td').nth(i).innerText()); }

test.describe('14 · Asset Work Orders tab - whole history and Customer filter', () => {

  test('10000813 · The asset Work Orders tab lists every owner work orders at this location @c10000813', async ({ s, page }) => {
    const PO = nm('BT-S14-1 Previous Owner'), O = nm('BT-S14-1 Owner'); const po = await customer(s, PO); const o = await customer(s, O);
    const H = await history(s, po, o, `BT-S14-1 Unit ${nm('').trim()}`); const B = await otherWorkplace(s); const w3 = await workOrderAt(s, o, { contact_id: H.ct, vehicle_id: H.a.vehicle_id }, B.id);
    await tab(page, H.a.vehicle_id, o); let r = await rows(page); await stepShot(page, 1);                                                                                // step 1
    expect(r.length).toBe(2); expect(r[0], 'oldest first').toContain(H.w1.number); expect(r[1]).toContain(H.w2.number); expect(r.join(' ')).not.toContain(w3.number);
    expect(await cell(page, H.w1.number, 'Customer')).toBe(PO); expect(await cell(page, H.w2.number, 'Customer')).toBe(O); expect(await heads(page)).not.toContain('Bill To');
    await expect(chip(page)).toContainText('Customer: All customers'); expect(await toolbarOneLine(page), 'Search, Status, the chip and New on one line').toBeTruthy();
    await page.setViewportSize({ width: 1600, height: 900 }); await page.waitForTimeout(2000); expect(await toolbarOneLine(page), 'nothing wraps at 1600').toBeTruthy(); await stepShot(page, 2);   // step 2
    const pre = H.w1.number.replace(/-\d+$/, '-').slice(0, 7); await page.locator('main').getByText(/Search/).first().click().catch(() => {}); await page.waitForTimeout(1000);
    await page.locator('main input:visible').first().fill(pre); await page.waitForTimeout(4000); r = await rows(page); await stepShot(page, 3);                            // step 3
    expect(r.join(' ')).toContain(H.w1.number); expect(r.join(' ')).toContain(H.w2.number); expect(await toolbarOneLine(page)).toBeTruthy();
    await page.setViewportSize({ width: 1440, height: 900 });
    // step 4: the header's location picker → Change Location → Location B (restored to the home location in finally)
    const home = process.env.BT_WORKPLACE_ID!;
    try {
      const hdr = page.locator('header').getByText(new RegExp((await call(s, '/api/staff/my-workplaces')).j?.data?.find?.((x: any) => String(x.id) === home)?.name?.split(' ')[0] || 'Fort')).first();
      // 16 Dec 2026 (Staging): click the picker BUTTON holding the full home location name (a bare first word can hit another element), and say
      // what the menu offers when "Change Location" is not in it, so a failure names its cause.
      const homeName = (await call(s, '/api/staff/my-workplaces')).j?.data?.find?.((x: any) => String(x.id) === home)?.name || '';
      const pick = homeName ? page.locator('header').locator('button, [role=button], .q-btn, .q-item').filter({ hasText: homeName }).first() : hdr;
      // 16 Dec 2026 (Staging v26.50.2): the location name sits inside the top bar's "Profile" button (role banner, no <header>) — click that button.
      const prof = page.getByRole('button', { name: 'Profile' }).first();
      await (await prof.count() ? prof : (await pick.count() ? pick : hdr)).click(); await page.waitForTimeout(1500);
      const chg = page.locator('.q-menu:visible .q-item').filter({ hasText: 'Change Location' }).first();
      if (!(await chg.count())) throw new Error('header menu has no "Change Location"; it offers: ' + JSON.stringify(await page.locator('.q-menu:visible .q-item').allInnerTexts()));
      await chg.click(); await page.waitForTimeout(1500);
      // 16 Dec 2026 (Staging): every location starts with "Staging", so the first word picked the CURRENT location again and the check passed on it — use the FULL name.
      const esc = B.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); await page.locator('.q-menu:visible').last().getByText(new RegExp('^\\s*' + esc + '\\s*$')).first().click(); await page.waitForTimeout(6000);
      await expect(page.getByRole('button', { name: 'Profile' }).first(), 'the top bar now shows Location B').toContainText(B.name);
      await page.goto(`${APP}/customers/vehicle/${H.a.vehicle_id}/work-orders?companyId=${o}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); await clearSearch(page); await stepShot(page, 5);   // step 5
      // 17 Dec 2026 (hand-over proof h1b): the list can take longer than the fixed 6 s after a location switch (rows were still empty) — poll for it.
      await expect.poll(async () => (await rows(page)).join(' '), { timeout: 30_000, message: 'Location B work order listed' }).toContain(w3.number);
      r = await rows(page); expect(r.join(' ')).toContain(w3.number); expect(r.join(' ')).not.toContain(H.w1.number); expect(r.join(' ')).not.toContain(H.w2.number);
    } finally { await call(s, '/api/iam/change-location', { workplace_id: home, workplace_timezone: 'America/Chicago' }, 'POST', home); }
  });

  test('10000816 · The Customer chip lists customers and Bill Tos A to Z and filters by either @c10000816', async ({ s, page }) => {
    const M = nm('BT-S14-2 Mesa Owner'), A = nm('BT-S14-2 Alder Payer'), Z = nm('BT-S14-2 Zinnia Previous Owner'); const m = await customer(s, M); const al = await customer(s, A); const z = await customer(s, Z);
    const H = await history(s, z, m, `BT-S14-2 Unit ${nm('').trim()}`, al);
    await tab(page, H.a.vehicle_id, m); const r = await rows(page); expect(r.length).toBe(2); await stepShot(page, 1);                                                    // step 1
    const hs = await heads(page); expect(hs.indexOf('Bill To'), 'Bill To right after Customer').toBe(hs.indexOf('Customer') + 1); expect(await cell(page, H.w2.number, 'Bill To')).toBe(A); expect(await cell(page, H.w1.number, 'Bill To')).toBe('');
    await chip(page).click(); await page.waitForTimeout(1500); const t = norm(await panel(page).innerText()); await stepShot(page, 2);                                    // step 2
    expect(t).toMatch(new RegExp(`All customers.*All customers are included\\. Pick one or more to narrow\\..*${A}.*${M}.*${Z}`)); await expect(panel(page).locator('input:not([type=checkbox])')).toHaveCount(0);
    await tick(page, A); await expect(panel(page)).toContainText('1 selected'); await expect(chip(page)).toContainText(/Customer:/); await stepShot(page, 3);               // step 3
    await outside(page); let rr = await rows(page); expect(rr.length).toBe(1); expect(rr[0]).toContain(H.w2.number); await stepShot(page, 4);                            // step 4
    await chip(page).click(); await page.waitForTimeout(1500); await expect(panel(page)).toContainText(A); await stepShot(page, 5);                                      // step 5
    await tick(page, Z); await stepShot(page, 6);                                                                                                                         // step 6
    await outside(page); rr = await rows(page); expect(rr.length).toBe(2); await stepShot(page, 7);                                                                       // step 7
  });

  test('10000819 · The Customer chip offers search only once it has more than 8 options @c10000819', async ({ s, page }) => {
    test.setTimeout(480_000);
    const O = nm('BT-S14-5 Owner'), Q = nm('BT-S14-5 Quillfeather Fleet'); const o = await customer(s, O); const payers: string[] = []; for (let i = 1; i <= 7; i++) payers.push(await customer(s, nm(`BT-S14-5 Payer ${i}`))); await customer(s, Q);
    const a = await asset(s, o, `BT-S14-5 Unit ${nm('').trim()}`); await workOrderAt(s, o, a); for (const p of payers) { const w = await workOrderAt(s, o, a); await billTo(s, w.id, p); } const last = await workOrderAt(s, o, a);
    await tab(page, a.vehicle_id, o); expect((await rows(page)).length).toBe(9); await stepShot(page, 1);                                                                // step 1
    await chip(page).click(); await page.waitForTimeout(1500); await expect(panel(page).locator('input:not([type=checkbox])')).toHaveCount(0); await stepShot(page, 2);                       // step 2: 8 options, no search
    expect((await panel(page).getByRole('checkbox').count()) - 1, '8 customer options').toBe(8); await outside(page);
    await openJob(page, last.id); await expect(woBillTo(page)).toContainText(/This customer/i); await stepShot(page, 3);                                                 // steps 3–4
    await woBillTo(page).click(); await page.waitForTimeout(1800); await woBillTo(page).locator('input').fill(Q); await page.waitForTimeout(2500); await page.locator('.q-menu:visible .q-item').filter({ hasText: Q }).first().click(); await page.waitForTimeout(2500); await stepShot(page, 5);   // step 5
    await expect(woBillTo(page)).toContainText(Q); await stepShot(page, 6);                                                                                               // step 6
    await tab(page, a.vehicle_id, o); expect((await rows(page)).length).toBe(9); expect(await cell(page, last.number, 'Bill To')).toBe(Q); await stepShot(page, 7);      // step 7
    await chip(page).click(); await page.waitForTimeout(1500); const si = panel(page).locator('input:not([type=checkbox])').first(); await expect(si).toBeVisible(); await stepShot(page, 8);  // step 8
    await expect(si).toHaveAttribute('placeholder', /Search customers/i).catch(async () => expect(panel(page)).toContainText('Search customers'));
    await si.fill('Quillfeather'); await page.waitForTimeout(2000); const opts = (await panel(page).getByRole('checkbox').allInnerTexts()).map(norm).filter((x) => x && !/^All customers/.test(x)); await stepShot(page, 9);   // step 9
    expect(opts.every((x) => x.includes('Quillfeather')), 'only Quillfeather left').toBeTruthy(); expect(opts.length).toBeGreaterThan(0);
  });

  for (const [id, k, mode] of [['10000823', 'S14-3', 'other-asset'], ['10005344', 'S14-8', 'come-back']] as const) {
    test(`${id} · The Customer filter ${mode === 'other-asset' ? 'resets when another asset is opened' : 'is not remembered when you come back to the same asset'} @c${id}`, async ({ s, page }) => {
      const PO = nm(`BT-${k} Previous Owner`), O = nm(`BT-${k} Owner`); const po = await customer(s, PO); const o = await customer(s, O);
      const H = await history(s, po, o, `BT-${k} Unit One ${nm('').trim()}`);
      await tab(page, H.a.vehicle_id, o); expect((await rows(page)).length).toBe(2); await stepShot(page, 1);                                                            // step 1
      await chip(page).click(); await page.waitForTimeout(1500); await expect(panel(page)).toContainText('All customers'); await stepShot(page, 2);                     // step 2
      await tick(page, PO); await expect(panel(page)).toContainText('1 selected'); await stepShot(page, 3);                                                              // step 3
      await outside(page); const r = await rows(page); expect(r.length).toBe(1); expect(r[0]).toContain(H.w1.number); await stepShot(page, 4);                          // step 4
      if (mode === 'other-asset') { const a2 = await asset(s, o, `BT-S14-3 Unit Two ${nm('').trim()}`); const w3 = await workOrderAt(s, o, a2);
        await tab(page, a2.vehicle_id, o); await expect(chip(page)).toContainText('Customer: All customers'); expect((await rows(page)).join(' ')).toContain(w3.number); }   // step 5
      else await openCustomer(page, o); await stepShot(page, 5);                                                                                                           // step 5 (the owner's page)
      await tab(page, H.a.vehicle_id, o); await expect(chip(page)).toContainText('Customer: All customers'); expect((await rows(page)).length).toBe(2); await stepShot(page, 6);   // step 6
    });
  }

  test('10000824 · Adding Imported to the Status filter disables and clears the Customer filter @c10000824', async ({ s, page }) => {
    const PO = nm('BT-S14-4 Previous Owner'), O = nm('BT-S14-4 Owner'); const po = await customer(s, PO); const o = await customer(s, O); const H = await history(s, po, o, `BT-S14-4 Unit ${nm('').trim()}`);
    await tab(page, H.a.vehicle_id, o); expect((await rows(page)).length).toBe(2); await stepShot(page, 1);                                                              // step 1
    await chip(page).click(); await page.waitForTimeout(1500); await expect(panel(page)).toContainText('All customers'); await stepShot(page, 2);                       // step 2
    await tick(page, PO); await outside(page); expect((await rows(page)).length).toBe(1); await stepShot(page, 3);                                                       // steps 3–4
    await statusImported(page); await expect(chip(page)).toContainText('Customer: All customers'); expect(await chipDisabled(page), 'the chip is disabled').toBeTruthy(); await stepShot(page, 5);   // step 5
    await statusImported(page); expect(await chipDisabled(page), 'clickable again').toBeFalsy(); await expect(chip(page)).toContainText('Customer: All customers'); await stepShot(page, 6);   // step 6
  });

  test('10000825 · The Bill To column shows even before the rows that bill someone else load @c10000825', async ({ s, page }) => {
    test.setTimeout(600_000);
    const O = nm('BT-S14-6 Owner'), P1 = nm('BT-S14-6 Payer One'), P2 = nm('BT-S14-6 Payer Two'); const o = await customer(s, O); const p1 = await customer(s, P1); const p2 = await customer(s, P2);
    const a = await asset(s, o, `BT-S14-6 Unit ${nm('').trim()}`); for (let i = 0; i < 30; i++) await workOrderAt(s, o, a);
    const w31 = await workOrderAt(s, o, a); await billTo(s, w31.id, p1); const w32 = await workOrderAt(s, o, a); await billTo(s, w32.id, p2);
    await tab(page, a.vehicle_id, o); await stepShot(page, 1);                                                                                                            // step 1
    const hs = await heads(page); expect(hs.indexOf('Bill To'), 'a Bill To column after Customer, already').toBe(hs.indexOf('Customer') + 1);
    const first = await rows(page); expect(first.join(' ')).not.toContain(w32.number);
    for (let i = 0; i < 20 && !(await row(page, w32.number).count()); i++) { await page.mouse.move(700, 600); await page.mouse.wheel(0, 1500); await page.waitForTimeout(800); const next = page.locator('button:visible').filter({ hasText: /chevron_right|navigate_next/ }).last(); if (await next.isEnabled().catch(() => false)) { await next.click().catch(() => {}); await page.waitForTimeout(2500); } }
    expect(await cell(page, w31.number, 'Bill To')).toBe(P1); expect(await cell(page, w32.number, 'Bill To')).toBe(P2); await stepShot(page, 2);                           // step 2
  });
  test('10001742 · Design: Long names stay in their asset tab cells and nothing moves sideways @c10001742', async ({ s, page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    const O = nm('BT-S14-7 Owner'), L = nm('BT-S14-7 Northern Plains Heavy Truck and Trailer Repair Services West'), N = `BT-S14-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, Y = nm('BT-S14-7 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons');
    const o = await customer(s, O); const ids: Record<string, string> = {}; for (const n of [L, N, Y]) ids[n] = await customer(s, n);
    const a = await asset(s, o, 'BT-S14-7 Unit'); const jobs: Record<string, string> = {};
    jobs.self = (await workOrderAt(s, o, a)).number; for (const n of [L, N, Y]) { const w = await workOrderAt(s, o, a); await billTo(s, w.id, ids[n]); jobs[n] = w.number; }
    await tab(page, a.vehicle_id, o); const hs = await heads(page); expect(hs.indexOf('Bill To'), 'a Bill To column after Customer').toBe(hs.indexOf('Customer') + 1); await stepShot(page, 1);   // step 1
    for (const n of [L, N, Y]) expect(await cell(page, jobs[n], 'Bill To')).toBe(n);                                                          // names exactly as saved
    const cells = page.locator('main tbody tr:visible td'); expect(await overflowing(cells), 'each long name stays inside its own cell').toEqual([]);
    const before = await toolbarOneLine(page); expect(before, 'step 2: the toolbar sits on one line').toBeTruthy(); await stepShot(page, 2);                           // step 2 (positions noted)
    await chip(page).click(); await page.waitForTimeout(1800); const items = (await panel(page).getByRole('checkbox').allInnerTexts()).map(norm); await stepShot(page, 3);   // step 3
    for (const n of [O, L, N, Y]) expect(items.some((t) => t.includes(n)), `${n} listed (panel shows: ${items.join(' | ').slice(0, 400)})`).toBeTruthy();
    expect(await overflowing(panel(page).getByRole('checkbox'), panel(page)), 'each name stays inside its row').toEqual([]);
    await tick(page, N); await stepShot(page, 4);                                                                                                                         // step 4
    const ticked = await panel(page).getByRole('checkbox').evaluateAll((es) => es.filter((e) => e.getAttribute('aria-checked') === 'true' || e.querySelector('[aria-checked="true"], .q-checkbox__inner--truthy')).map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()));
    expect(ticked.length, 'only one row ticked').toBe(1); expect(ticked[0]).toContain(N);
    await outside(page); const ct = norm(await chip(page).innerText()); expect(ct).toMatch(/^Customer:/); expect(ct, 'the chip shows the start of the name, shortened').toMatch(/BT-S14-7\s*North/); await stepShot(page, 5);   // step 5
    const r = await rows(page); expect(r.filter((x) => /\d/.test(x)).length, 'only the work order billed to the long unspaced name').toBe(1); expect(r[0]).toContain(jobs[N]);
    expect(await toolbarOneLine(page), 'search, Status, chip and New on one line').toBeTruthy(); expect(await overflowing(page.locator('main tbody tr:visible td'))).toEqual([]);
    await statusImported(page); expect(norm(await chip(page).innerText())).toContain('All customers'); expect(await chipDisabled(page), 'the Customer chip is disabled').toBeTruthy(); await stepShot(page, 6);   // step 6
  });
});

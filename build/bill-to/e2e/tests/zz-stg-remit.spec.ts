// zz-stg-remit.spec.ts — 17 Dec 2026, Staging: the four Remit Payment To tests of run 62 that need a location's Remit To set a particular way.
//   @r10000935 (item 296730) modern BATCH invoice from AccountingHub, location with no Remit To      → no Remit Payment To on either page
//   @r10005339 (item 296739) LEGACY invoice, location with no Remit To                              → Remit Payment To filled with the shop's details
//   @r10005478 (item 309184) modern invoice at "BT-S8-22 Coast" (custom BC Remit To, long city)     → province + postal code stay on one line in every block
//   @r10005479 (item 309185) the same on LEGACY at "BT-S8-23 Coast"
//   @remitlocs  makes the two Coast locations (same calls the Settings > Locations > New Location window sends on the QA site, run62/p62/*.json).
// "No Remit To": the location form has no "none" choice (Staging and the QA site, L0898) — handled as on the QA site 10 Dec (results 91427 / 91324):
// the test runs at a location whose Remit To is "To this address" (Staging Lethbridge - 4310). The Coast tests must run with BT_WORKPLACE set to
// that location, so the browser and the work order are both there.
// TRAPS: (1) remit details are captured when the invoice is created, and an invoice made behind the screen at a "To this address" location keeps
// none (L0796) — every invoice here is made with the Finance tab's "Create Invoice" button; (2) never close what Create Invoice opens (L0856);
// (3) the legacy switch is organisation-wide and is switched back in `finally`, read back; (4) AccountingHub rows arrive after a sync (retry loop).
// Evidence: BT_EVREMIT (default /tmp/claude-0/ev-remit)/<case>/ — pdf-<n>.pdf + items-<n>.json + screen pictures + facts.json.
import { test, expect, stepShot } from '../fixtures/test.js';
import { call, customer, setCustomer, assetYmm, workOrderOn, billTo, makeComplete, view, setDesign, design, nm } from '../fixtures/api.js';
import { openCustomer, norm, settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf, block, BLOCKS, type PdfItem } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';
import fs from 'node:fs';

const EV = (c: string) => { const d = `${process.env.BT_EVREMIT || '/tmp/claude-0/ev-remit'}/${c}/`; fs.mkdirSync(d, { recursive: true }); return d; };
const ADDR = (a1: string, city: string, st: string, zip: string, cc = 'CA') => ({ address_1: a1, address_2: null, city, state_or_province: st, postal_code: zip, country_code: cc });
async function cust(s: any, name: string, extra: Record<string, unknown>) { const id = await customer(s, name, null, extra); await setCustomer(s, id, name, extra); return id; }
/** work order for cid (billed to payer if given), Complete, then invoiced ON SCREEN with the Finance tab's Create Invoice button */
async function jobOnScreen(s: any, page: Page, cid: string, unit: string, payer?: string) {
  const a = await assetYmm(s, cid, unit); const id = (await workOrderOn(s, cid, a)).id; if (payer) await billTo(s, id, payer); await makeComplete(s, id);
  await openFinance(page, id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await expect(ci, 'Create Invoice on the Finance tab').toBeVisible({ timeout: 15000 });
  await ci.click(); await page.waitForTimeout(8000); await settleAfterCreateInvoice(page);
  const v = await view(s, id); expect(String(v.status), `${v.display_number} invoiced with the button`).toMatch(/invoiced/i); return { id, number: v.display_number as string };
}
function keep(dir: string, n: number, pdf: { bytes: Buffer; items: PdfItem[]; text: string }) { fs.writeFileSync(`${dir}pdf-${n}.pdf`, pdf.bytes); fs.writeFileSync(`${dir}items-${n}.json`, JSON.stringify(pdf.items)); }
const heads = (items: PdfItem[], pg: number, re: RegExp) => items.filter((i) => i.page === pg && re.test(i.str.trim()));
/** the lines of one block, top to bottom (items sharing a y are one line) */
function lines(items: PdfItem[], k: 'c' | 'b' | 'r', pg = 1) { return block(items, BLOCKS[k], Object.values(BLOCKS), pg); }
async function legacy<T>(s: any, fn: () => Promise<T>) { const was = await setDesign(s, 'legacy'); try { expect(await design(s)).toBe('legacy'); return await fn(); } finally { await setDesign(s, (was as any) || 'modern'); expect(await design(s)).toBe(was || 'modern'); } }

test('make the two Coast locations @remitlocs', async ({ s }) => {
  const have = ((await call(s, '/api/workplaces')).j?.data?.collection || (await call(s, '/api/workplaces')).j?.data || []).map((w: any) => w.name);
  const made: any = {};
  for (const name of ['BT-S8-22 Coast', 'BT-S8-23 Coast']) { if (have.includes(name)) { made[name] = 'exists'; continue; }
    const r = await call(s, '/api/remit-to-address/create', { id: '', company_name: 'ZZ Remit Coast', address1: '1 Remit Wharf', address2: null, state_or_province: 'British Columbia', city: 'Port Peterchester Heights North', country_code: 'CA', postal_code: 'V8W 1N6', telephone: '(250) 555 - 0133', isIBS: false });
    const rid = r.j?.data?.remit_to_address_id; expect(rid, `${name}: remit address created (${r.status})`).toBeTruthy();
    const w = await call(s, '/api/workplaces/create', { name, address_1: '1 Coast Harbour Road', city: 'Victoria', state_or_province: 'British Columbia', postal_code: 'V8W 2B1', country_code: 'CA', telephone: '(250) 555 - 0122', timezone: 'America/Vancouver', color: '#2276DA', shop_id: null, remit_to: rid, shop_supplies_charge: null, min_shop_supplies_charge: null, max_shop_supplies_charge: null, shopSupplyPercentageEnabled: false, remit_to_type: 2, sales_tax_rounding_mode: 'line_by_line', tax: { id: '819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b', name: 'GST' }, another: false, logoSource: 'organization' });
    made[name] = { status: w.status, body: JSON.stringify(w.j).slice(0, 200) }; expect(w.status, `${name}: location created`).toBeLessThan(300); }
  const after = ((await call(s, '/api/workplaces')).j?.data?.collection || (await call(s, '/api/workplaces')).j?.data || []).filter((w: any) => /BT-S8-2[23] Coast/.test(w.name)).map((w: any) => ({ id: w.id, name: w.name, remit_to_type: w.remit_to_type, remit: w.remitToAddress?.company_name || null, city: w.remitToAddress?.city || null }));
  fs.writeFileSync(EV('locs') + 'locs.json', JSON.stringify({ made, after }, null, 1)); console.log('remitlocs', JSON.stringify(after)); expect(after.length).toBe(2);
});

test('10000935 · A batch invoice prints no Remit Payment To when the location has no Remit To @r10000935', async ({ s, page }) => {
  test.setTimeout(20 * 60_000); const D = EV('10000935'); const F: any = { loc: process.env.BT_WORKPLACE };
  const P = nm('BT-S8-10 Payer'), C = nm('BT-S8-10 Customer'); const p = await cust(s, P, ADDR('10 Payer Road', 'Calgary', 'Alberta', 'T2P 1J9')); const c = await cust(s, C, ADDR('10 Customer Road', 'Calgary', 'Alberta', 'T2P 1J8'));
  const j1 = await jobOnScreen(s, page, c, 'BT-S8-10-1 Unit', p); const j2 = await jobOnScreen(s, page, p, 'BT-S8-10-2 Unit'); Object.assign(F, { P, C, n1: j1.number, n2: j2.number });
  await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                                                  // step 1
  await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(5000);
  for (const n of [j1.number, j2.number]) await expect(page.locator('main tbody tr:visible').filter({ hasText: n }).first()).toBeVisible(); await stepShot(page, 2);         // step 2
  for (const [k, n] of [[3, j1.number], [4, j2.number]] as const) { const r = page.locator('main tbody tr:visible').filter({ hasText: n }).first(); await r.locator('.q-checkbox:visible').first().click(); await page.waitForTimeout(1000); await expect(r.locator('.q-checkbox[aria-checked=true]')).toHaveCount(1); await stepShot(page, k); }   // steps 3–4
  const ah = (n: string) => `S-${n.replace(/^.*-/, '')}`; let ok = false;
  for (let t = 0; t < 16 && !ok; t++) { await page.goto(`${APP}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
    const cf = page.locator('main button').filter({ hasText: /^Customer/ }).first(); await cf.click(); await page.waitForTimeout(2500);
    const clr = page.locator('.q-menu:visible [data-test-id=filter_clear_selection_customer_id]'); if (await clr.count() && await clr.isEnabled()) { await clr.click().catch(() => {}); await page.waitForTimeout(2500); if (!(await page.locator('.q-menu:visible input').count())) { await cf.click(); await page.waitForTimeout(2500); } }
    await page.locator('.q-menu:visible input').first().fill(P); await page.waitForTimeout(3500); const opt = page.locator(`.q-menu:visible [role=checkbox][aria-label="${P}"]`).first();
    if (await opt.count()) { if ((await opt.getAttribute('aria-checked')) !== 'true') await opt.click(); await page.waitForTimeout(2500); } await page.keyboard.press('Escape'); await page.waitForTimeout(5000);
    const tx = (await page.locator('main tbody tr:visible').allInnerTexts()).join(' '); ok = tx.includes(ah(j1.number)) && tx.includes(ah(j2.number)); if (!ok) await page.waitForTimeout(25_000); }
  expect(ok, 'both invoices arrived in AccountingHub').toBeTruthy();
  for (const n of [j1.number, j2.number]) await page.locator('main tbody tr:visible').filter({ has: page.locator('td').filter({ hasText: new RegExp(`^\\s*${ah(n)}\\s*$`) }) }).first().locator('.q-checkbox, [role=checkbox]').first().click();
  await page.screenshot({ path: D + 'screen-5-ah-ticked.png' });
  const pdf = await printPdf(page, () => page.getByRole('button', { name: /Print 2 selected/i }).click()); keep(D, 5, pdf); const items = pdf.items;
  const pages = [...new Set(items.map((i) => i.page))]; const pageOf = (n: string) => pages.find((pg) => items.some((i) => i.page === pg && i.str.includes(n.replace(/^INV-/, '')))) ?? -1;
  const p1 = pageOf(j1.number), p2 = pageOf(j2.number); Object.assign(F, { p1, p2, pages: pages.length, c1: lines(items, 'c', p1), b1: lines(items, 'b', p1), b2: lines(items, 'b', p2), remitHeads: pages.map((pg) => heads(items, pg, BLOCKS.r).length) }); fs.writeFileSync(D + 'facts.json', JSON.stringify(F, null, 1));
  expect(p1, `${j1.number} is in the batch`).toBeGreaterThan(0); expect(p2, `${j2.number} is in the batch`).toBeGreaterThan(0);
  expect(F.c1, 'page 1: Customer block').toContain(C); expect(F.b1, 'page 1: Bill To block').toContain(P); expect(heads(items, p1, BLOCKS.r), `${j1.number}: no Remit Payment To`).toHaveLength(0);
  expect(heads(items, p2, BLOCKS.c), `${j2.number}: no Customer block`).toHaveLength(0); expect(F.b2).toContain(P); expect(heads(items, p2, BLOCKS.r), `${j2.number}: no Remit Payment To`).toHaveLength(0);
});

test('10005339 · Legacy fills Remit Payment To with the shop\'s details when no Remit To is set @r10005339', async ({ s, page }) => {
  test.setTimeout(15 * 60_000); const D = EV('10005339'); const F: any = { loc: process.env.BT_WORKPLACE };
  const C = nm('BT-S8-21 Customer'), P = nm('BT-S8-21 Payer'), S1 = nm('BT-S8-21 Solo'); const c = await cust(s, C, ADDR('21 Customer Road', 'Calgary', 'Alberta', 'T2P 2J1')); const p = await cust(s, P, ADDR('21 Payer Road', 'Calgary', 'Alberta', 'T2P 2J2')); const so = await cust(s, S1, ADDR('21 Solo Road', 'Calgary', 'Alberta', 'T2P 2J3'));
  const j1 = await jobOnScreen(s, page, c, 'BT-S8-21-1 Unit', p); const j2 = await jobOnScreen(s, page, so, 'BT-S8-21-2 Unit'); Object.assign(F, { C, P, S1, n1: j1.number, n2: j2.number });
  await legacy(s, async () => {
    await openFinance(page, j1.id); await page.waitForTimeout(2000); await stepShot(page, 1); await page.screenshot({ path: D + 'screen-1-finance.png' });                    // step 1
    let pdf = await printPdf(page); keep(D, 2, pdf); let it = pdf.items; Object.assign(F, { c2: lines(it, 'c'), b2: lines(it, 'b'), r2: lines(it, 'r'), x2: ['c', 'b', 'r'].map((k) => heads(it, 1, (BLOCKS as any)[k])[0]?.x ?? -1) });
    await openFinance(page, j2.id); await page.waitForTimeout(2000); await stepShot(page, 3); await page.screenshot({ path: D + 'screen-3-finance.png' });                    // step 3
    pdf = await printPdf(page); keep(D, 4, pdf); it = pdf.items; Object.assign(F, { c4: heads(it, 1, BLOCKS.c).length, b4: lines(it, 'b'), r4: lines(it, 'r'), x4: ['b', 'r'].map((k) => heads(it, 1, (BLOCKS as any)[k])[0]?.x ?? -1) });
  });
  fs.writeFileSync(D + 'facts.json', JSON.stringify(F, null, 1));
  expect(F.c2, 'step 2: Customer block').toContain(C); expect(F.b2, 'step 2: Bill To block').toContain(P); expect(F.x2[0] < F.x2[1] && F.x2[1] < F.x2[2], 'step 2: Customer, Bill To, Remit left to right').toBeTruthy();
  expect(F.r2, 'step 2: Remit Payment To filled with the shop\'s details').toMatch(/Lethbridge|4310/);
  expect(F.c4, 'step 4: no Customer block').toBe(0); expect(F.b4).toContain(S1); expect(F.x4[0] < F.x4[1], 'step 4: Bill To left, Remit right').toBeTruthy(); expect(F.r4, 'step 4: Remit filled with the shop\'s details').toMatch(/Lethbridge|4310/);
});

for (const [cid, tag, legacyDesign] of [['10005478', 'BT-S8-22', false], ['10005479', 'BT-S8-23', true]] as const) {
  test(`${cid} · ${legacyDesign ? 'Legacy' : 'Modern'} invoice keeps province and postal code together in every block @r${cid}`, async ({ s, page }) => {
    test.setTimeout(15 * 60_000); const D = EV(cid); const F: any = { loc: process.env.BT_WORKPLACE };
    expect(process.env.BT_WORKPLACE, `run with BT_WORKPLACE="${tag} Coast"`).toBe(`${tag} Coast`);
    const C = nm(`${tag} Customer`), P = nm(`${tag} Payer`);
    const c = await cust(s, C, ADDR('8237 Brittney Divide Industrial Park Access Road', 'Port Peterchester Heights North', 'British Columbia', 'P5H 7C4'));
    const p = await cust(s, P, ADDR('4100 South Lake Tahoe Boulevard Building C', 'South Lake Tahoe Junction Crossing', 'California', '96150-1234', 'US'));
    const j = await jobOnScreen(s, page, c, `${tag} Unit`, p); Object.assign(F, { C, P, n: j.number });
    const run = async () => { await openFinance(page, j.id); await page.waitForTimeout(2000); await stepShot(page, 1); await page.screenshot({ path: D + 'screen-1-finance.png' });
      const pdf = await printPdf(page); keep(D, 2, pdf); return pdf.items; };
    const it = legacyDesign ? await legacy(s, run) : await run();
    // TRAP (17 Dec first run): the product joins "British Columbia P5H 7C4" with NON-BREAKING spaces (\u00a0) — normalise before matching, and match
    // only inside the block's own column (the shop's header also prints "Victoria, British Columbia" at the top left)
    const nb = (t: string) => t.replace(/\u00a0/g, ' ');
    // a run belongs to the block whose HEADING CENTRE is nearest its own centre (legacy centres Bill To and right-aligns Remit, so left edges differ)
    const hc = (k: 'c' | 'b' | 'r') => { const h = heads(it, 1, BLOCKS[k])[0]; return h ? h.x + (h.w || 0) / 2 : -9999; };
    const colX = (k: 'c' | 'b' | 'r') => heads(it, 1, BLOCKS[k])[0]?.x ?? -999;
    const inCol = (k: 'c' | 'b' | 'r', x: number, w = 0) => { const m = x + w / 2; const ks = (['c', 'b', 'r'] as const).filter((q) => hc(q) > -9999); return ks.sort((p, q) => Math.abs(hc(p) - m) - Math.abs(hc(q) - m))[0] === k; };
    const pairs: [('c' | 'b' | 'r'), string, string][] = [['c', 'British Columbia', 'P5H 7C4'], ['b', 'California', '96150-1234'], ['r', 'British Columbia', 'V8W 1N6']];
    F.pairs = pairs.map(([k, a, b]) => { const runs = it.filter((i) => i.page === 1 && i.y < (heads(it, 1, BLOCKS.c)[0]?.y ?? 9999) && inCol(k, i.x, i.w) && (nb(i.str).includes(a) || nb(i.str).includes(b))).map((i) => ({ y: Math.round(i.y), x: Math.round(i.x), str: nb(i.str) }));
      const together = runs.some((r) => r.str.includes(a) && r.str.includes(b) && /^[,\s]*$/.test(r.str.slice(r.str.indexOf(a) + a.length, r.str.indexOf(b)))) || runs.some((r) => r.str.includes(a) && runs.some((q) => q.str.includes(b) && Math.abs(q.y - r.y) <= 2));
      return { block: k, a, b, runs, together }; });
    F.c = lines(it, 'c'); F.b = lines(it, 'b'); F.r = lines(it, 'r'); fs.writeFileSync(D + 'facts.json', JSON.stringify(F, null, 1));
    expect(colX('c'), 'positive control: the Customer heading was found').toBeGreaterThan(-999);
    for (const pr of F.pairs) { expect(pr.runs.length, `${pr.block}: "${pr.a}" / "${pr.b}" printed in the block`).toBeGreaterThan(0); expect(pr.together, `${pr.block}: "${pr.a}" and "${pr.b}" on one line`).toBeTruthy(); }
  });
}

// @dremit — 17 Dec 2026: the four print-layout DESIGN tests (run 62 items 296907 / 296908 / 296914 / 296916) on the current Staging build, at
// "Staging Lethbridge - 4310" (Remit To "To this address" — the "no Remit To" of the legacy tests is handled as on the QA site 10 Dec, see header):
//   10005390 modern, billed to someone else → three boxes CUSTOMER / BILL TO / REMIT PAYMENT TO (shop)   · 10005397 modern, pays for itself → BILL TO + REMIT, no CUSTOMER
//   10005391 legacy, billed to someone else → Customer left, Bill To centred, Remit right (shop)          · 10005399 legacy, pays for itself → Bill To left, Remit right, no Customer
// The PDFs are kept for the hand judgement against each test's design picture (pdfpic.py); the expects below only check the facts.
test('Design print layouts, modern and legacy, two-party and one-party @dremit', async ({ s, page }) => {
  test.setTimeout(20 * 60_000); const D = EV('design-remit'); const F: any = { loc: process.env.BT_WORKPLACE };
  const ph = { telephone: '4035550136' };
  const C = nm('BT-D-36 Customer'), P = nm('BT-D-36 Payer'), S1 = nm('BT-D-42 Customer');
  const c = await cust(s, C, { ...ADDR('36 Customer Road', 'Calgary', 'Alberta', 'T2P 3J1'), address_2: 'Unit 36', ...ph }); const p = await cust(s, P, { ...ADDR('36 Payer Road', 'Calgary', 'Alberta', 'T2P 3J2'), ...ph });
  const so = await cust(s, S1, { ...ADDR('42 Solo Road', 'Calgary', 'Alberta', 'T2P 3J3'), ...ph });
  const j1 = await jobOnScreen(s, page, c, 'BT-D-36 Unit', p); const j2 = await jobOnScreen(s, page, so, 'BT-D-42 Unit'); Object.assign(F, { C, P, S1, n1: j1.number, n2: j2.number, design0: await design(s) });
  const shoot = async (tag: string) => {
    for (const [k, j] of [['two', j1], ['one', j2]] as const) {
      await openFinance(page, j.id); await page.waitForTimeout(2000); await page.screenshot({ path: `${D}screen-${tag}-${k}-finance.png` });
      const pdf = await printPdf(page); fs.writeFileSync(`${D}pdf-${tag}-${k}.pdf`, pdf.bytes); fs.writeFileSync(`${D}items-${tag}-${k}.json`, JSON.stringify(pdf.items));
      F[`${tag}-${k}`] = { c: heads(pdf.items, 1, BLOCKS.c).length ? lines(pdf.items, 'c') : '', b: lines(pdf.items, 'b'), r: lines(pdf.items, 'r'), x: ['c', 'b', 'r'].map((q) => heads(pdf.items, 1, (BLOCKS as any)[q])[0]?.x ?? -1) };
    }
  };
  if (F.design0 !== 'legacy') await shoot('modern'); else { await setDesign(s, 'modern'); try { await shoot('modern'); } finally { await setDesign(s, 'legacy'); } }
  await legacy(s, () => shoot('legacy'));
  fs.writeFileSync(D + 'facts.json', JSON.stringify(F, null, 1));
  for (const tag of ['modern', 'legacy']) {
    expect(F[`${tag}-two`].c, `${tag} two-party: Customer block`).toContain(C); expect(F[`${tag}-two`].b, `${tag} two-party: Bill To block`).toContain(P); expect(F[`${tag}-two`].r, `${tag} two-party: Remit = the shop`).toMatch(/Lethbridge|4310/);
    expect(F[`${tag}-one`].c, `${tag} one-party: no Customer block`).toBe(''); expect(F[`${tag}-one`].b).toContain(S1); expect(F[`${tag}-one`].r, `${tag} one-party: Remit = the shop`).toMatch(/Lethbridge|4310/);
  }
});

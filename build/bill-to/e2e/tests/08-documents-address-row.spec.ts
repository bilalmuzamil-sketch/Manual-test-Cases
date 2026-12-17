// 08 · Customer, Bill To and Remit Payment To on invoices and estimates — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 9–11 Dec 2026, run62/s08a.mjs, s08b.mjs, seed08*.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 8 and the design — quoted
// in the manual case.
// WHAT THESE SPECS PROVE AND WHAT THEY DO NOT: the PDF is read as text WITH POSITIONS (fixtures/pdf.ts) — which blocks print, left-to-right order,
// what each block holds and does not hold, headings' exact wording, lines kept together. The box STYLING (rounded corners, gray border, centred
// text) is a picture check and stays with the manual run; each test names it in its title as "(text)".
// Not automated here (see README): 10000764 and 10000935 (batch invoice printed from AccountingHub, needs the accounting role and its service);
// 10000926, 10005339, 10005478, 10005479 (need a location with a specific Remit To setup — still to write); 10005176 (Skipped);
// 10000767 (Staging - release day); 10001762 (layout overflow inside boxes — picture check).
// TRAPS: the Location must have a Remit To (Fort Worth Fleet Center: "ZZ Remit Fort Worth"); legacy tests switch the organisation's document
// design and ALWAYS switch it back (read back); Create Invoice pops a payment window that is closed before printing.
import { test, expect, stepShot, evDir } from '../fixtures/test.js';
import { call, customer, setCustomer, assetYmm, workOrderOn, partSale, partSaleWithVehicle, billTo, approve, makeComplete, invoiceWO, reverseInvoice, view, setDesign, design, nm, remitName } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, woBillTo, norm, saveCustomerWindow, settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf, column, xOf, type PdfItem, blockOf, block, BLOCKS, blockOverlaps } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';
import fs from 'fs';

const ADDR = (a1: string | null, a2: string | null, city: string | null, prov: string | null, pc: string | null, cc = 'CA') => ({ address_1: a1, address_2: a2, city, state_or_province: prov, postal_code: pc, country_code: cc });
const FULL = (n: string) => ADDR(`${n} Payer Road`, null, 'Calgary', 'Alberta', 'T2P 1J9');
const BRIT = ADDR('8237 Brittney Divide', 'Apt. 891', 'Walshhaven', 'British Columbia', 'P5H 7C4');
async function cust(s: any, name: string, extra: Record<string, unknown>) { const id = await customer(s, name, null, extra); await setCustomer(s, id, name, extra); return id; }
/** heading positions (case-insensitive exact match of a whole text run) */
const hx = (items: PdfItem[], h: RegExp) => items.find((i) => i.page === 1 && h.test(i.str.trim()))?.x ?? -1;
const H = { c: /^customer$/i, b: /^bill to$/i, r: /^remit payment to$/i };
const col = (items: PdfItem[], which: 'c' | 'b' | 'r') => blockOf(items, which);   // fixtures/pdf.ts block(): both designs, stops before the unit table
async function job(s: any, cid: string, unit: string, o: { payer?: string; state: 'approved' | 'invoiced'; ps?: boolean; vehicle?: boolean; ymm?: [number, string] }) {
  let id: string; if (o.ps && !o.vehicle) id = (await partSale(s, cid)).id; else { const a = await assetYmm(s, cid, unit, o.ymm); id = o.ps ? (await partSaleWithVehicle(s, cid, a)).id : (await workOrderOn(s, cid, a)).id; }
  if (o.payer) await billTo(s, id, o.payer); if (o.state === 'approved') await approve(s, id); else { await makeComplete(s, id); await invoiceWO(s, id); } return id;
}
async function pdfOf(page: Page, id: string, ps = false) { await openFinance(page, id, ps); await expect(page.locator('main')).toContainText(/Invoice|Estimate/); return printPdf(page); }
/** The three-block row: Customer left of Bill To left of Remit Payment To (Remit rightmost). */
function expectThree(items: PdfItem[]) { const c = hx(items, H.c), b = hx(items, H.b), r = hx(items, H.r); expect(c, 'a Customer block').toBeGreaterThan(-1); expect(b, 'Bill To right of Customer').toBeGreaterThan(c); expect(r, 'Remit Payment To rightmost').toBeGreaterThan(b); }
function expectNoCustomer(items: PdfItem[]) { expect(hx(items, H.c), 'no Customer block').toBe(-1); expect(hx(items, H.b)).toBeGreaterThan(-1); }
async function legacy<T>(s: any, fn: () => Promise<T>) { const was = await setDesign(s, 'legacy'); try { expect(await design(s)).toBe('legacy'); return await fn(); } finally { await setDesign(s, (was as any) || 'modern'); expect(await design(s)).toBe(was || 'modern'); } }

test.describe('08 · Customer, Bill To and Remit Payment To on invoices and estimates', () => {
  test.beforeAll(async ({ s }) => { expect(await design(s), 'precondition: the organisation document design is modern').toBe('modern'); });

  test('10000753 · An invoice billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000753', async ({ s, page }) => {
    const C = nm('BT-S8-1 Customer'), P = nm('BT-S8-1 Payer'); const c = await cust(s, C, { ...BRIT, telephone: '555-0181' }); const p = await cust(s, P, { ...FULL('BT-S8-1'), telephone: '555-0182' });
    const id = await job(s, c, 'BT-S8-1 Unit', { payer: p, state: 'invoiced', ymm: [2024, 'International'] });
    const { items, text } = await pdfOf(page, id); await stepShot(page, 1);                                                                                            // steps 1–2
    expectThree(items); expect(items.some((i) => i.str.trim() === 'CUSTOMER'), 'heading CUSTOMER').toBeTruthy();
    const cc = col(items, 'c'); expect(cc).toContain(C); expect(cc).toContain('8237 Brittney Divide'); expect(cc).toContain('Apt. 891'); expect(cc).toMatch(/Walshhaven.*British Columbia.*P5H 7C4/);
    expect(cc, 'no phone in the Customer box').not.toMatch(/555.?0181/); for (const x of ['BT-S8-1 Unit', '2024', 'International', 'CV515']) expect(cc, `the Customer box does not print ${x}`).not.toContain(x);
    const bb = col(items, 'b'); expect(bb).toContain(P); expect(bb).toMatch(/555.?0182/);
    expect(norm(text), 'the asset table prints the unit').toContain('BT-S8-1 Unit'); expect(norm(text)).not.toMatch(/ship to/i);
    expect(col(items, 'r')).toContain(await remitName(s));
  });

  test('10000755 · An estimate billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000755', async ({ s, page }) => {
    const C = nm('BT-S8-5 Customer'), P = nm('BT-S8-5 Payer'); const c = await cust(s, C, FULL('BT-S8-5 C')); const p = await cust(s, P, FULL('BT-S8-5'));
    const id = await job(s, c, 'BT-S8-5 Unit', { payer: p, state: 'approved' });
    const { items } = await pdfOf(page, id); expectThree(items); expect(col(items, 'c')).toContain(C); expect(col(items, 'b')).toContain(P); expect(col(items, 'r')).toContain(await remitName(s));
  });

  // 16 Dec 2026 (Staging): 10000926 was manual-only on the QA site because it needs a location whose Remit To is "To this address". On Staging the home
  // location "Staging Lethbridge - 4310" already remits to itself (remit_to = its own id, remit_to_type 1 = "To this address" in WorkplaceDialog) — nothing to change.
  test('10000926 · Modern prints the location\'s own details in Remit Payment To when its Remit To is "To this address" (text) @c10000926', async ({ s, page }) => {
    const wp = (await call(s, '/api/workplaces?per_page=100')).j?.data; const L: any[] = wp?.collection ?? wp ?? []; const home = L.find((w: any) => String(w.id) === process.env.BT_WORKPLACE_ID);
    expect(home && String(home.remit_to) === String(home.id), 'site precondition: this location\'s Remit To is "To this address"').toBeTruthy();
    expect(await setDesign(s, 'modern')).toBeTruthy(); expect(await design(s)).toBe('modern');
    const C = nm('BT-S8-2 Customer'), P = nm('BT-S8-2 Payer'), S1 = nm('BT-S8-2 Solo'); const c = await cust(s, C, FULL('BT-S8-2 C')); const p = await cust(s, P, FULL('BT-S8-2 P')); const so = await cust(s, S1, FULL('BT-S8-2 S'));
    // L0796: an invoice made BEHIND the screen at a "To this address" location saves an empty remit — make both invoices with the Create Invoice button.
    const id1 = await job(s, c, 'BT-S8-2 Unit', { payer: p, state: 'approved' }); const id2 = await job(s, so, 'BT-S8-2 Solo Unit', { state: 'approved' });
    for (const id of [id1, id2]) { await makeComplete(s, id); await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); expect((await view(s, id)).status, 'invoiced on screen').toMatch(/invoiced/i); }
    const locName = String(home.name); const locWord = locName.split(' - ')[0];
    await openFinance(page, id1); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 1);                                              // step 1
    let pdf = await printPdf(page); const F926: Record<string, unknown> = { loc: locName, inv1: (await view(s, id1)).display_number, inv2: (await view(s, id2)).display_number, heads1: pdf.items.filter((i: any) => /^(customer|bill to|remit payment to)$/i.test(i.str.trim())).map((i: any) => i.str), remit1: col(pdf.items, 'r'), text1: norm(pdf.text).slice(0, 900) }; fs.mkdirSync(evDir('c926'), { recursive: true }); fs.writeFileSync(`/tmp/claude-0/c926/facts-${Date.now()}.json`, JSON.stringify(F926, null, 1)); await stepShot(page, 2);
    expectThree(pdf.items); expect(col(pdf.items, 'c')).toContain(C); expect(col(pdf.items, 'b')).toContain(P); expect(col(pdf.items, 'r'), "Remit Payment To = the location's own name").toContain(locWord); await stepShot(page, 2);   // step 2
    console.log('remit block (1):', col(pdf.items, 'r'));
    await openFinance(page, id2); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 3);                                              // step 3
    pdf = await printPdf(page); console.log('heads2', JSON.stringify(pdf.items.filter((i: any) => /^(customer|bill to|remit payment to)$/i.test(i.str.trim())).map((i: any) => i.str)), 'text2', norm(pdf.text).slice(0, 600)); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(S1); expect(col(pdf.items, 'r'), "Remit Payment To = the location's own name").toContain(locWord); await stepShot(page, 4);   // step 4
    console.log('remit block (2):', col(pdf.items, 'r'));
  });

  test('10000758 · The Customer block drops missing address parts and prints the name alone (text) @c10000758', async ({ s, page }) => {
    const P = nm('BT-S8-3 Payer'); const p = await cust(s, P, FULL('BT-S8-3'));
    const cases: [string, ReturnType<typeof ADDR>, RegExp, RegExp][] = [
      ['No Street', ADDR(null, null, 'Port Peterchester', 'Yukon', 'Y5P 3K3'), /No Street \d+ Port Peterchester, Yukon,? Y5P 3K3/, /,\s*,|^\s*,/],
      ['No City', ADDR('965 Smith Course', null, null, 'Yukon', 'Y5P 3K3'), /965 Smith Course Yukon,? Y5P 3K3/, /Course\s*,\s*Yukon|,\s*Yukon/],
      ['No Postal', ADDR('965 Smith Course', null, 'Port Peterchester', 'Yukon', null), /965 Smith Course Port Peterchester, Yukon/, /Yukon\s*,/],
      ['No Address', ADDR(null, null, null, null, null), /No Address \d+$/, /,/],
    ];
    for (const [k, addr, want, bad] of cases) {
      const C = nm(`BT-S8-3 ${k}`); const c = await cust(s, C, addr); const id = await job(s, c, `BT-S8-3 ${k} Unit`, { payer: p, state: 'approved' });
      const { items } = await pdfOf(page, id); const cc = col(items, 'c'); await stepShot(page, 1);                                                                   // steps 1–8
      expect(cc, `${k}: the Customer block`).toMatch(want); expect(cc, `${k}: no stray comma or gap`).not.toMatch(bad);
      expect(col(items, 'b'), 'Bill To still prints the payer').toContain(P);
    }
  });

  for (const [id, k, veh] of [['10000762', 'S8-6', true], ['10000763', 'S8-7', false]] as const) {
    test(`${id} · A part sale invoice ${veh ? 'with' : 'without'} a vehicle prints Customer, Bill To and Remit boxes (text) @c${id}`, async ({ s, page }) => {
      const C = nm(`BT-${k} Customer`), P = nm(`BT-${k} Payer`); const c = await cust(s, C, FULL(`BT-${k} C`)); const p = await cust(s, P, FULL(`BT-${k}`));
      const jid = await job(s, c, `BT-${k} Unit`, { payer: p, state: 'invoiced', ps: true, vehicle: veh, ymm: veh ? [2011, 'Hyundai'] : undefined });
      const { items } = await pdfOf(page, jid, true); expectThree(items); const cc = col(items, 'c'); expect(cc).toContain(C); expect(col(items, 'b')).toContain(P);
      if (veh) for (const x of [`BT-${k} Unit`, '2011', 'Hyundai', 'Santa Fe']) expect(cc, `no ${x} in the Customer box`).not.toContain(x);
    });
  }

  test('10000766 · A self-billed invoice keeps one joined Bill To and Remit box (text) @c10000766', async ({ s, page }) => {
    const P = nm('BT-S8-9 Payer'), C = nm('BT-S8-9 Customer'); const p = await cust(s, P, FULL('BT-S8-9')); const c = await cust(s, C, FULL('BT-S8-9 C'));
    const w1 = await job(s, p, 'BT-S8-9-1 Unit', { state: 'invoiced' }); const w2 = await job(s, c, 'BT-S8-9-2 Unit', { payer: p, state: 'invoiced' });
    let pdf = await pdfOf(page, w1); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(P); const remit1 = col(pdf.items, 'r'); expect(remit1).toContain(await remitName(s)); await stepShot(page, 1);   // steps 1–2
    pdf = await pdfOf(page, w2); expectThree(pdf.items); expect(col(pdf.items, 'c')).toContain(C); expect(col(pdf.items, 'b')).toContain(P); expect(col(pdf.items, 'r'), 'the same Remit details').toBe(remit1); await stepShot(page, 3);   // steps 3–4
  });

  test('10001759 · An invoice keeps its saved customer name and address after a rename (text) @c10001759', async ({ s, page }) => {
    const C = nm('BT-S8-4 Customer'), P = nm('BT-S8-4 Payer'); const c = await cust(s, C, ADDR('100 First Avenue', null, 'Calgary', 'Alberta', 'T2P 1J9')); const p = await cust(s, P, FULL('BT-S8-4'));
    const id = await job(s, c, 'BT-S8-4 Unit', { payer: p, state: 'invoiced' });
    let { items } = await pdfOf(page, id); expect(col(items, 'c')).toContain(C); expect(col(items, 'c')).toContain('100 First Avenue'); expect(col(items, 'b')).toContain(P); await stepShot(page, 1);   // steps 1–2
    await openCustomer(page, c); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); const d = dlg(page); await stepShot(page, 3);   // steps 3–4
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(nm('BT-S8-4 Renamed')); await d.locator('label').filter({ hasText: /^\s*Address 1/ }).locator('input').fill('200 Second Avenue'); await stepShot(page, 5);   // steps 5–6
    await saveCustomerWindow(page); await expect(page.locator('main')).toContainText('200 Second Avenue'); await stepShot(page, 7);   // step 7
    ({ items } = await pdfOf(page, id)); const cc = col(items, 'c'); await stepShot(page, 8);                                                                          // steps 8–9
    expect(cc).toContain(C); expect(cc).toContain('100 First Avenue'); expect(cc).not.toContain('Renamed'); expect(cc).not.toContain('200 Second Avenue');
    await openJob(page, id); await page.locator(`text=${C}`).first().hover().catch(() => {}); await page.waitForTimeout(800); await stepShot(page, 10);                // step 10
    await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);
  });

  test('10005175 · A self-billed invoice keeps one Bill To block after Reverse and Change Customer (text) @c10005175', async ({ s, page }) => {
    const S1 = nm('BT-S8-14 Solo'), O = nm('BT-S8-14 Other'); const so = await cust(s, S1, FULL('BT-S8-14 S')); const o = await cust(s, O, { ...FULL('BT-S8-14 O'), credit_term: 'Net 30', credit_limit: 5000 });   // 16 Dec (Staging): Charge Account needs credit room, else it is greyed out   // on Net 30, so its invoice can be charged to its account (case precondition)
    await assetYmm(s, o, 'BT-S8-14 Other Unit');
    const id = await job(s, so, 'BT-S8-14 Unit', { state: 'invoiced' });
    let pdf = await pdfOf(page, id); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(S1); await stepShot(page, 1);                                 // steps 1–2
    await reverseInvoice(s, (await view(s, id)).invoice_id); expect((await view(s, id)).status).toMatch(/complete/i); await stepShot(page, 3);                        // step 3 (Reverse by the app's call — the screen route is covered in 05/06)
    await openJob(page, id); await page.locator(`text=${S1}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500); await stepShot(page, 4);   // step 4
    const d = dlg(page); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(O); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: O }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); await page.waitForTimeout(1200); }
    await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000); await stepShot(page, 5);                                     // step 5
    await expect(page.locator('body')).toContainText(O); await expect(woBillTo(page)).toContainText(/This customer/i);
    await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(5000); await stepShot(page, 6);   // step 6
    // 16 Dec 2026 (Staging v26.50.2, read in TransactionsPaymentDialog): the button stays greyed out with "Cannot charge account unless 'charge account' is selected as the payment method" — pick that method first.
    { const pw = page.locator('.q-dialog:visible').last(); await pw.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Charge Account/i }).first().click(); await page.waitForTimeout(1000); }
    const charge = page.locator('.q-dialog:visible [data-test-id=button_charge_account]').first(); await expect(charge, 'the payment window offers Charge Account (Net 30)').toBeVisible({ timeout: 15000 }); await expect(charge).toBeEnabled({ timeout: 10000 }); await charge.click(); await page.waitForTimeout(3000);   // the case's own step
    await openFinance(page, id);
    expect((await view(s, id)).status).toMatch(/invoiced/i);
    pdf = await printPdf(page); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(O); expect(norm(pdf.text)).not.toContain(S1); await stepShot(page, 7);   // step 7
  });

  // ---- legacy document design (switched for the test and switched back) ----
  test('10005333 · Legacy invoice billed to someone else prints Customer, Bill To, Remit (text) @c10005333', async ({ s, page }) => {
    const C = nm('BT-S8-15 Customer'), P = nm('BT-S8-15 Payer'); const c = await cust(s, C, { ...BRIT, telephone: '555-0151' }); const p = await cust(s, P, { ...FULL('BT-S8-15'), telephone: '555-0152' });
    const id = await job(s, c, 'BT-S8-15 Unit', { payer: p, state: 'invoiced' });
    await legacy(s, async () => { const { items, text } = await pdfOf(page, id); expectThree(items);
      expect(items.some((i) => i.str.trim() === 'Remit Payment To'), 'heading reads "Remit Payment To"').toBeTruthy();
      const cc = col(items, 'c'); expect(cc).toContain(C); expect(cc).toContain('8237 Brittney Divide'); expect(cc).toContain('Apt. 891'); expect(cc).toMatch(/Walshhaven.*British Columbia.*P5H 7C4/); expect(cc).not.toContain('BT-S8-15 Unit');
      const row = cc + ' ' + col(items, 'b'); expect(row, 'no phone in the address row').not.toMatch(/555.?015[12]/); expect(col(items, 'b')).toContain(P);
      expect(norm(text)).toContain('BT-S8-15 Unit'); expect(norm(text)).not.toMatch(/ship to/i); });
  });

  test('10005334 · Legacy estimate billed to someone else prints Customer, Bill To, Remit (text) @c10005334', async ({ s, page }) => {
    const C = nm('BT-S8-16 Customer'), P = nm('BT-S8-16 Payer'); const c = await cust(s, C, FULL('BT-S8-16 C')); const p = await cust(s, P, FULL('BT-S8-16'));
    const id = await job(s, c, 'BT-S8-16 Unit', { payer: p, state: 'approved' });
    await legacy(s, async () => { const { items } = await pdfOf(page, id); expectThree(items); expect(col(items, 'c')).toContain(C); expect(col(items, 'b')).toContain(P);
      expect(items.some((i) => i.str.trim() === 'Remit Payment To')).toBeTruthy(); });
  });

  test('10005335 · An estimate Customer block shows the customer current address (text) @c10005335', async ({ s, page }) => {
    const C = nm('BT-S8-17 Customer'), P = nm('BT-S8-17 Payer'); const c = await cust(s, C, ADDR('100 First Avenue', null, 'Calgary', 'Alberta', 'T2P 1J9')); const p = await cust(s, P, FULL('BT-S8-17'));
    const id = await job(s, c, 'BT-S8-17 Unit', { payer: p, state: 'approved' });
    let { items } = await pdfOf(page, id); expect(col(items, 'c')).toContain(C); expect(col(items, 'c')).toContain('100 First Avenue'); await stepShot(page, 1);   // steps 1–2
    await openCustomer(page, c); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); const d = dlg(page); await stepShot(page, 3);   // steps 3–4
    const a1 = d.locator('label').filter({ hasText: /^\s*Address 1/ }).locator('input'); await expect(a1).toHaveValue('100 First Avenue'); await a1.fill('200 Second Avenue'); await stepShot(page, 5);   // step 5
    await saveCustomerWindow(page); await expect(page.locator('main')).toContainText('200 Second Avenue'); await stepShot(page, 6);   // step 6
    ({ items } = await pdfOf(page, id)); expect(col(items, 'c')).toContain('200 Second Avenue'); expect(col(items, 'c')).not.toContain('100 First Avenue'); await stepShot(page, 7);   // steps 7–8
  });

  for (const [id, k, veh] of [['10005336', 'S8-18', true], ['10005337', 'S8-19', false]] as const) {
    test(`${id} · Legacy part sale invoice ${veh ? 'with' : 'without'} a vehicle prints the three address blocks (text) @c${id}`, async ({ s, page }) => {
      const C = nm(`BT-${k} Customer`), P = nm(`BT-${k} Payer`); const c = await cust(s, C, FULL(`BT-${k} C`)); const p = await cust(s, P, FULL(`BT-${k}`));
      const jid = await job(s, c, `BT-${k} Unit`, { payer: p, state: 'invoiced', ps: true, vehicle: veh, ymm: veh ? [2011, 'Hyundai'] : undefined });
      await legacy(s, async () => { const { items } = await pdfOf(page, jid, true); expectThree(items); const cc = col(items, 'c'); expect(cc).toContain(C); expect(col(items, 'b')).toContain(P);
        if (veh) for (const x of [`BT-${k} Unit`, '2011', 'Hyundai', 'Santa Fe']) expect(cc).not.toContain(x); });
    });
  }

  test('10005338 · On legacy a Customer block moves no existing block and Remit stays in place (text) @c10005338', async ({ s, page }) => {
    const P = nm('BT-S8-20 Payer'), C = nm('BT-S8-20 Customer'); const p = await cust(s, P, FULL('BT-S8-20')); const c = await cust(s, C, FULL('BT-S8-20 C'));
    const w1 = await job(s, p, 'BT-S8-20-1 Unit', { state: 'invoiced' }); const w2 = await job(s, c, 'BT-S8-20-2 Unit', { payer: p, state: 'invoiced' });
    await legacy(s, async () => {
      const a = await pdfOf(page, w1); expectNoCustomer(a.items); expect(hx(a.items, H.r), 'Remit on the right').toBeGreaterThan(hx(a.items, H.b)); await stepShot(page, 1);   // steps 1–2
      const b = await pdfOf(page, w2); expectThree(b.items); await stepShot(page, 3);                                                                                // steps 3–4
      expect(Math.abs(hx(b.items, H.r) - hx(a.items, H.r)), 'Remit Payment To in the same right-hand place').toBeLessThan(3); expect(col(b.items, 'r')).toBe(col(a.items, 'r'));
      const heads = (it: PdfItem[]) => it.filter((i) => i.page === 1 && /^[A-Z][A-Z /#]{3,}$/.test(i.str.trim())).map((i) => i.str.trim());
      for (const h of heads(a.items)) expect(heads(b.items), `heading "${h}" still prints`).toContain(h);
    });
  });
  test('10001762 · Design: Long and special-character names stay inside their address blocks (text) @c10001762', async ({ s, page }) => {
    const LC = `BT-S8-12 NorthernPlainsHeavyTruckandTrailerRepairServicesWest${nm('').trim()}`, SC = nm('BT-S8-12 A&B O\'Neil <1> & Sons') + '"', LP = `BT-S8-12 PrairieRoseOilfieldServicesandHeavyHaulPartnersEast${nm('').trim()}`;
    const lc = await cust(s, LC, ADDR('8237 Brittney Divide Apartment 463', 'Building 891 Rear Entrance', 'Walshhaven', 'British Columbia', 'P5H 7C4')); const sc = await cust(s, SC, FULL('BT-S8-12 S')); const lp = await cust(s, LP, FULL('BT-S8-12 P'));
    const j1 = await job(s, lc, 'BT-S8-12-1 Unit', { payer: lp, state: 'invoiced' }), j2 = await job(s, sc, 'BT-S8-12-2 Unit', { payer: lp, state: 'invoiced' });
    const check = async (id: string, cname: string, d: string) => { const { items } = await pdfOf(page, id); expectThree(items);
      expect(col(items, 'c').replace(/\s+/g, ''), `${d}: the customer name is printed whole in the Customer block`).toContain(cname.replace(/\s+/g, '')); expect(col(items, 'b').replace(/\s+/g, '')).toContain(LP.replace(/\s+/g, ''));
      expect(blockOverlaps(items), `${d}: no text runs into the next block`).toEqual([]); };
    await check(j1, LC, 'modern 1'); await check(j2, SC, 'modern 2'); await stepShot(page, 1);                                                                          // steps 1–4 (symbols as typed: compared character for character)
    await legacy(s, async () => { await check(j1, LC, 'legacy 1'); await check(j2, SC, 'legacy 2'); }); await stepShot(page, 5);                                       // steps 5–8 (switched back in finally)
  });

  test('10000764 · A batch invoice gives only the invoice billed to someone else a Customer block (text) @c10000764', async ({ s, page }) => {
    test.setTimeout(15 * 60_000);
    const P = nm('BT-S8-8 Payer'), C = nm('BT-S8-8 Customer'); const p = await cust(s, P, FULL('BT-S8-8 P')); const c = await cust(s, C, FULL('BT-S8-8 C'));
    const j1 = await job(s, c, 'BT-S8-8-1 Unit', { payer: p, state: 'invoiced' }), j2 = await job(s, p, 'BT-S8-8-2 Unit', { state: 'invoiced' }); const n1 = (await view(s, j1)).display_number, n2 = (await view(s, j2)).display_number;
    await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                                          // step 1
    await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(5000);
    for (const n of [n1, n2]) await expect(page.locator('main tbody tr:visible').filter({ hasText: n }).first()).toBeVisible(); await stepShot(page, 2);               // step 2
    for (const n of [n1, n2]) { const r = page.locator('main tbody tr:visible').filter({ hasText: n }).first(); await r.locator('.q-checkbox:visible').first().click(); await page.waitForTimeout(1000); await expect(r.locator('.q-checkbox[aria-checked=true]')).toHaveCount(1); }   // steps 3–4
    // step 5: the batch invoice is printed from AccountingHub (Sales → Invoices, Customer filter, tick, "Print 2 selected") — rows arrive after a sync
    const ah = (n: string) => `S-${n.replace(/^.*-/, '')}`; let ok = false;
    for (let t = 0; t < 16 && !ok; t++) { await page.goto(`${APP}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
      const cf = page.locator('main button').filter({ hasText: /^Customer/ }).first(); await cf.click(); await page.waitForTimeout(2500);
      const clr = page.locator('.q-menu:visible [data-test-id=filter_clear_selection_customer_id]'); if (await clr.count() && await clr.isEnabled()) { await clr.click().catch(() => {}); await page.waitForTimeout(2500); if (!(await page.locator('.q-menu:visible input').count())) { await cf.click(); await page.waitForTimeout(2500); } }
      await page.locator('.q-menu:visible input').first().fill(P); await page.waitForTimeout(3500); const opt = page.locator(`.q-menu:visible [role=checkbox][aria-label="${P}"]`).first();
      if (await opt.count()) { if ((await opt.getAttribute('aria-checked')) !== 'true') await opt.click(); await page.waitForTimeout(2500); } await page.keyboard.press('Escape'); await page.waitForTimeout(5000);
      const tx = (await page.locator('main tbody tr:visible').allInnerTexts()).join(' '); ok = tx.includes(ah(n1)) && tx.includes(ah(n2)); if (!ok) await page.waitForTimeout(25_000); }
    expect(ok, 'both invoices arrived in AccountingHub').toBeTruthy();
    for (const n of [n1, n2]) await page.locator('main tbody tr:visible').filter({ has: page.locator('td').filter({ hasText: new RegExp(`^\\s*${ah(n)}\\s*$`) }) }).first().locator('.q-checkbox, [role=checkbox]').first().click();
    const { items } = await printPdf(page, () => page.getByRole('button', { name: /Print 2 selected/i }).click());
    const pages = [...new Set(items.map((i) => i.page))]; const pageOf = (n: string) => pages.find((pg) => items.some((i) => i.page === pg && i.str.includes(n.replace(/^INV-/, '')))) ?? -1;
    const p1 = pageOf(n1), p2 = pageOf(n2); expect(p1, `${n1} is in the batch`).toBeGreaterThan(0); expect(p2, `${n2} is in the batch`).toBeGreaterThan(0);
    const B = (pg: number, k: 'c' | 'b' | 'r') => block(items, BLOCKS[k], Object.values(BLOCKS), pg);
    expect(B(p1, 'c')).toContain(C); expect(B(p1, 'b')).toContain(P); expect(B(p1, 'r'), 'Remit Payment To filled').not.toBe('');
    expect(items.some((i) => i.page === p2 && /^customer$/i.test(i.str.trim())), `${n2}: no Customer block`).toBeFalsy(); expect(B(p2, 'b')).toContain(P);
    for (const pg of [p1, p2]) { const h = items.filter((i) => i.page === pg && /^remit payment to$/i.test(i.str.trim())); expect(h.length).toBeGreaterThan(0); expect(h.every((i) => i.str.trim() === 'Remit Payment To' || i.str.trim() === 'REMIT PAYMENT TO'), 'reads "Remit Payment To", not "Remit payment to"').toBeTruthy(); }
  });
});

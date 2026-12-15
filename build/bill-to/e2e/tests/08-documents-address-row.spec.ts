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
import { test, expect } from '../fixtures/test.js';
import { customer, setCustomer, assetYmm, workOrderOn, partSale, partSaleWithVehicle, billTo, approve, makeComplete, invoiceWO, reverseInvoice, view, setDesign, design, nm } from '../fixtures/api.js';
import { openCustomer, openJob, dlg, woBillTo, norm } from '../fixtures/ui.js';
import { openFinance, printPdf, column, xOf, type PdfItem } from '../fixtures/pdf.js';
import type { Page } from 'playwright/test';

const ADDR = (a1: string | null, a2: string | null, city: string | null, prov: string | null, pc: string | null, cc = 'CA') => ({ address_1: a1, address_2: a2, city, state_or_province: prov, postal_code: pc, country_code: cc });
const FULL = (n: string) => ADDR(`${n} Payer Road`, null, 'Calgary', 'Alberta', 'T2P 1J9');
const BRIT = ADDR('8237 Brittney Divide', 'Apt. 891', 'Walshhaven', 'British Columbia', 'P5H 7C4');
async function cust(s: any, name: string, extra: Record<string, unknown>) { const id = await customer(s, name, null, extra); await setCustomer(s, id, name, extra); return id; }
/** heading positions (case-insensitive exact match of a whole text run) */
const hx = (items: PdfItem[], h: RegExp) => items.find((i) => i.page === 1 && h.test(i.str.trim()))?.x ?? -1;
const H = { c: /^customer$/i, b: /^bill to$/i, r: /^remit payment to$/i };
const col = (items: PdfItem[], which: 'c' | 'b' | 'r') => { const labels = items.filter((i) => i.page === 1 && Object.values(H).some((re) => re.test(i.str.trim()))).map((i) => i.str.trim()); const me = items.find((i) => i.page === 1 && H[which].test(i.str.trim()))?.str.trim() || ''; return column(items, me, labels.filter((l) => l !== me), 1, 120); };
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
    const { items, text } = await pdfOf(page, id);                                                                                            // steps 1–2
    expectThree(items); expect(items.some((i) => i.str.trim() === 'CUSTOMER'), 'heading CUSTOMER').toBeTruthy();
    const cc = col(items, 'c'); expect(cc).toContain(C); expect(cc).toContain('8237 Brittney Divide'); expect(cc).toContain('Apt. 891'); expect(cc).toMatch(/Walshhaven.*British Columbia.*P5H 7C4/);
    expect(cc, 'no phone in the Customer box').not.toMatch(/555.?0181/); for (const x of ['BT-S8-1 Unit', '2024', 'International', 'CV515']) expect(cc, `the Customer box does not print ${x}`).not.toContain(x);
    const bb = col(items, 'b'); expect(bb).toContain(P); expect(bb).toMatch(/555.?0182/);
    expect(norm(text), 'the asset table prints the unit').toContain('BT-S8-1 Unit'); expect(norm(text)).not.toMatch(/ship to/i);
    expect(col(items, 'r')).toContain('ZZ Remit');
  });

  test('10000755 · An estimate billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000755', async ({ s, page }) => {
    const C = nm('BT-S8-5 Customer'), P = nm('BT-S8-5 Payer'); const c = await cust(s, C, FULL('BT-S8-5 C')); const p = await cust(s, P, FULL('BT-S8-5'));
    const id = await job(s, c, 'BT-S8-5 Unit', { payer: p, state: 'approved' });
    const { items } = await pdfOf(page, id); expectThree(items); expect(col(items, 'c')).toContain(C); expect(col(items, 'b')).toContain(P); expect(col(items, 'r')).toContain('ZZ Remit');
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
      const { items } = await pdfOf(page, id); const cc = col(items, 'c');                                                                   // steps 1–8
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
    let pdf = await pdfOf(page, w1); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(P); const remit1 = col(pdf.items, 'r'); expect(remit1).toContain('ZZ Remit');   // steps 1–2
    pdf = await pdfOf(page, w2); expectThree(pdf.items); expect(col(pdf.items, 'c')).toContain(C); expect(col(pdf.items, 'b')).toContain(P); expect(col(pdf.items, 'r'), 'the same Remit details').toBe(remit1);   // steps 3–4
  });

  test('10001759 · An invoice keeps its saved customer name and address after a rename (text) @c10001759', async ({ s, page }) => {
    const C = nm('BT-S8-4 Customer'), P = nm('BT-S8-4 Payer'); const c = await cust(s, C, ADDR('100 First Avenue', null, 'Calgary', 'Alberta', 'T2P 1J9')); const p = await cust(s, P, FULL('BT-S8-4'));
    const id = await job(s, c, 'BT-S8-4 Unit', { payer: p, state: 'invoiced' });
    let { items } = await pdfOf(page, id); expect(col(items, 'c')).toContain(C); expect(col(items, 'c')).toContain('100 First Avenue'); expect(col(items, 'b')).toContain(P);   // steps 1–2
    await openCustomer(page, c); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); const d = dlg(page);   // steps 3–4
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(nm('BT-S8-4 Renamed')); await d.locator('label').filter({ hasText: /^\s*Address 1/ }).locator('input').fill('200 Second Avenue');   // steps 5–6
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3000); await expect(page.locator('main')).toContainText('200 Second Avenue');   // step 7
    ({ items } = await pdfOf(page, id)); const cc = col(items, 'c');                                                                          // steps 8–9
    expect(cc).toContain(C); expect(cc).toContain('100 First Avenue'); expect(cc).not.toContain('Renamed'); expect(cc).not.toContain('200 Second Avenue');
    await openJob(page, id); await page.locator(`text=${C}`).first().hover().catch(() => {}); await page.waitForTimeout(800);                // step 10
    await expect(page.locator('[data-test-id=customer_card_change_action]')).toHaveCount(0);
  });

  test('10005175 · A self-billed invoice keeps one Bill To block after Reverse and Change Customer (text) @c10005175', async ({ s, page }) => {
    const S1 = nm('BT-S8-14 Solo'), O = nm('BT-S8-14 Other'); const so = await cust(s, S1, FULL('BT-S8-14 S')); const o = await cust(s, O, FULL('BT-S8-14 O'));
    await assetYmm(s, o, 'BT-S8-14 Other Unit');
    const id = await job(s, so, 'BT-S8-14 Unit', { state: 'invoiced' });
    let pdf = await pdfOf(page, id); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(S1);                                 // steps 1–2
    await reverseInvoice(s, (await view(s, id)).invoice_id); expect((await view(s, id)).status).toMatch(/complete/i);                        // step 3 (Reverse by the app's call — the screen route is covered in 05/06)
    await openJob(page, id); await page.locator(`text=${S1}`).first().hover(); await page.waitForTimeout(800); await page.locator('[data-test-id=customer_card_change_action]').first().click(); await page.waitForTimeout(2500);   // step 4
    const d = dlg(page); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(O); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: O }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); await page.waitForTimeout(1200); }
    await d.getByRole('button', { name: /update customer/i }).click(); await page.waitForTimeout(4000);                                     // step 5
    await expect(page.locator('body')).toContainText(O); await expect(woBillTo(page)).toContainText(/This customer/i);
    await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(5000);   // step 6
    const charge = page.locator('.q-dialog:visible button', { hasText: /Charge Account/ }).first(); if (await charge.count()) { await charge.click(); await page.waitForTimeout(3000); }
    expect((await view(s, id)).status).toMatch(/invoiced/i);
    pdf = await printPdf(page); expectNoCustomer(pdf.items); expect(col(pdf.items, 'b')).toContain(O); expect(norm(pdf.text)).not.toContain(S1);   // step 7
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
    let { items } = await pdfOf(page, id); expect(col(items, 'c')).toContain(C); expect(col(items, 'c')).toContain('100 First Avenue');   // steps 1–2
    await openCustomer(page, c); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); const d = dlg(page);   // steps 3–4
    const a1 = d.locator('label').filter({ hasText: /^\s*Address 1/ }).locator('input'); await expect(a1).toHaveValue('100 First Avenue'); await a1.fill('200 Second Avenue');   // step 5
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3000); await expect(page.locator('main')).toContainText('200 Second Avenue');   // step 6
    ({ items } = await pdfOf(page, id)); expect(col(items, 'c')).toContain('200 Second Avenue'); expect(col(items, 'c')).not.toContain('100 First Avenue');   // steps 7–8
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
      const a = await pdfOf(page, w1); expectNoCustomer(a.items); expect(hx(a.items, H.r), 'Remit on the right').toBeGreaterThan(hx(a.items, H.b));   // steps 1–2
      const b = await pdfOf(page, w2); expectThree(b.items);                                                                                // steps 3–4
      expect(Math.abs(hx(b.items, H.r) - hx(a.items, H.r)), 'Remit Payment To in the same right-hand place').toBeLessThan(3); expect(col(b.items, 'r')).toBe(col(a.items, 'r'));
      const heads = (it: PdfItem[]) => it.filter((i) => i.page === 1 && /^[A-Z][A-Z /#]{3,}$/.test(i.str.trim())).map((i) => i.str.trim());
      for (const h of heads(a.items)) expect(heads(b.items), `heading "${h}" still prints`).toContain(h);
    });
  });
});

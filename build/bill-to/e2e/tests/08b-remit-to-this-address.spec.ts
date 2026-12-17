// 08b · Customer, Bill To and Remit Payment To — the location whose Remit To is "To this address" (TMS run 62, section 08, case 10000926).
// Split out of 08-documents-address-row.spec.ts on 17 Dec 2026 (hand-over proof h1): every other section-08 test needs a location that remits to
// ANOTHER location and signs in at "Staging Heavy Duty"; this one needs a location that remits to ITSELF, so it signs in at the home location
// "Staging Lethbridge - 4310" (remit_to = its own id). A worker-level location can only be set per FILE (Playwright), hence the separate file.
// Source of the expected result: Bill To PRD v36 (Confluence 1003585538), Story 8, S8-R5 — "A location set to "To this address" prints no box." —
// and the PO's answer to question 46 (17 Dec 2026), both quoted in the manual case. L0796: an invoice made BEHIND the screen at such a location saves
// an empty remit, so both invoices are made with the Create Invoice button.
import { test, expect, stepShot, evDir } from '../fixtures/test.js';
import { call, customer, setCustomer, assetYmm, workOrderOn, partSale, partSaleWithVehicle, billTo, approve, makeComplete, invoiceWO, view, setDesign, design, nm } from '../fixtures/api.js';
import { settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf, type PdfItem, blockOf } from '../fixtures/pdf.js';
import { IS_STAGING } from '../fixtures/boot.js';
import fs from 'fs';

test.use({ workplace: process.env.BT_SELF_REMIT_WORKPLACE || (IS_STAGING ? 'Staging Lethbridge' : undefined) });

const ADDR = (a1: string | null, a2: string | null, city: string | null, prov: string | null, pc: string | null, cc = 'CA') => ({ address_1: a1, address_2: a2, city, state_or_province: prov, postal_code: pc, country_code: cc });
const FULL = (n: string) => ADDR(`${n} Payer Road`, null, 'Calgary', 'Alberta', 'T2P 1J9');
async function cust(s: any, name: string, extra: Record<string, unknown>) { const id = await customer(s, name, null, extra); await setCustomer(s, id, name, extra); return id; }
const hx = (items: PdfItem[], h: RegExp) => items.find((i) => i.page === 1 && h.test(i.str.trim()))?.x ?? -1;
const H = { c: /^customer$/i, b: /^bill to$/i, r: /^remit payment to$/i };
const col = (items: PdfItem[], which: 'c' | 'b' | 'r') => blockOf(items, which);   // fixtures/pdf.ts block(): both designs, stops before the unit table
function expectNoCustomer(items: PdfItem[]) { expect(hx(items, H.c), 'no Customer block').toBe(-1); expect(hx(items, H.b)).toBeGreaterThan(-1); }
async function job(s: any, cid: string, unit: string, o: { payer?: string; state: 'approved' | 'invoiced'; ps?: boolean; vehicle?: boolean; ymm?: [number, string] }) {
  let id: string; if (o.ps && !o.vehicle) id = (await partSale(s, cid)).id; else { const a = await assetYmm(s, cid, unit, o.ymm); id = o.ps ? (await partSaleWithVehicle(s, cid, a)).id : (await workOrderOn(s, cid, a)).id; }
  if (o.payer) await billTo(s, id, o.payer); if (o.state === 'approved') await approve(s, id); else { await makeComplete(s, id); await invoiceWO(s, id); } return id;
}

test.describe('08 · Customer, Bill To and Remit Payment To on invoices and estimates', () => {
  test('10000926 · Modern prints no Remit Payment To box when the location\'s Remit To is "To this address" (text) @c10000926', async ({ s, page }) => {
    const wp = (await call(s, '/api/workplaces?per_page=100')).j?.data; const L: any[] = wp?.collection ?? wp ?? []; const home = L.find((w: any) => String(w.id) === process.env.BT_WORKPLACE_ID);
    expect(home && String(home.remit_to) === String(home.id), 'site precondition: this location\'s Remit To is "To this address"').toBeTruthy();
    expect(await setDesign(s, 'modern')).toBeTruthy(); expect(await design(s)).toBe('modern');
    const C = nm('BT-S8-2 Customer'), P = nm('BT-S8-2 Payer'), S1 = nm('BT-S8-2 Solo'); const c = await cust(s, C, FULL('BT-S8-2 C')); const p = await cust(s, P, FULL('BT-S8-2 P')); const so = await cust(s, S1, FULL('BT-S8-2 S'));
    const id1 = await job(s, c, 'BT-S8-2 Unit', { payer: p, state: 'approved' }); const id2 = await job(s, so, 'BT-S8-2 Solo Unit', { state: 'approved' });
    for (const id of [id1, id2]) { await makeComplete(s, id); await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page); expect((await view(s, id)).status, 'invoiced on screen').toMatch(/invoiced/i); }
    await openFinance(page, id1); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 1);                                              // step 1
    let pdf = await printPdf(page);
    fs.writeFileSync(`${evDir('c926')}/facts-${Date.now()}.json`, JSON.stringify({ loc: String(home.name), inv1: (await view(s, id1)).display_number, inv2: (await view(s, id2)).display_number, heads1: pdf.items.filter((i: any) => /^(customer|bill to|remit payment to)$/i.test(i.str.trim())).map((i: any) => i.str) }, null, 1));
    const c1 = hx(pdf.items, H.c), b1 = hx(pdf.items, H.b);
    expect(c1, 'a Customer box').toBeGreaterThan(-1); expect(b1, 'Bill To right of Customer').toBeGreaterThan(c1); expect(hx(pdf.items, H.r), 'no Remit Payment To box').toBe(-1);
    expect(col(pdf.items, 'c')).toContain(C); expect(col(pdf.items, 'b')).toContain(P); await stepShot(page, 2);                                                       // step 2
    await openFinance(page, id2); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 3);                                              // step 3
    pdf = await printPdf(page); expectNoCustomer(pdf.items); expect(hx(pdf.items, H.r), 'no Remit Payment To box').toBe(-1); expect(col(pdf.items, 'b')).toContain(S1); await stepShot(page, 4);   // step 4
  });
});

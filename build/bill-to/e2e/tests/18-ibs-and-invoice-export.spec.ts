// 18 · IBS and invoice export — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10 Dec 2026, run62/s19i.mjs, seed19.mjs) before it
// was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 19 (IBS and export) — quoted in the case.
// NOT automated here: 10000857 and 10000860 ("Staging - …", release day: they compare with before-values taken on Staging).
// SITE FACTS (L0792): qb1 is NOT connected to IBS, but a customer's "IBS" field (customers/change `ibs`) still makes its invoices print
// "<name> (IBS#: N)", switches Remit Payment To to the organization's ONE "IBS Remit To Address" (Settings → IBS), and puts the invoice in
// Reports → IBS Batches → Ready To Send. There is no per-IBS-account remit-to, so "the payer's remit-to, not the branch's" is checked as: the IBS
// remit is printed, the same on estimate and invoice.
// TRAPS encoded below:
//  - Create Invoice opens "New Customer Payment": NEVER close it (closing cancels the invoice, L0789) — settleAfterCreateInvoice reloads instead.
//  - Reports → "Export Reports" opens a WINDOW (the URL stays on the last report). Its field labels are lower-case in the DOM ("Date range",
//    capitalised by CSS) — match /…/i; menu items carry a hidden "check" word — match /(^|\s)Customer Invoice\s*$/.
//  - The export date is the location's date: use Custom from yesterday to tomorrow, never "Today".
//  - IBS Batches → "Create Batch" moves the ticked invoice to Sent and downloads batch_export.csv (Acct# = the IBS number).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, asset, workOrderAt, billTo, makeComplete, invoiceWO, completeLines, fixedLine, STAMP, nm } from '../fixtures/api.js';
import { clickCreateInvoice, openCustomer, dlg, menuItems, norm, settleAfterCreateInvoice } from '../fixtures/ui.js';
import { openFinance, printPdf, column, type PdfItem, blockOf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import fs from 'fs';
import type { Page } from 'playwright/test';

const ibsNo = (k: number) => `7${STAMP.padStart(5, '0')}${k}`;            // a fresh 7-digit IBS number per run and customer
const H = { c: /^customer$/i, b: /^bill to$/i, r: /^remit payment to$/i };
const col = (items: PdfItem[], which: 'c' | 'b' | 'r') => blockOf(items, which);   // fixtures/pdf.ts block(): both designs, stops before the unit table
async function cust(s: any, name: string, extra: Record<string, unknown> = {}) { const id = await customer(s, name, null, { shop_supplies_charge: 0 }); await setCustomer(s, id, name, { shop_supplies_charge: 0, ...extra }); return id; }
async function completeJob(s: any, cid: string, unit: string, payer?: string) { const W = await workOrderAt(s, cid, await asset(s, cid, unit)); if (payer) await billTo(s, W.id, payer); await fixedLine(s, W.id, '100.00'); await completeLines(s, W.id); return W; }
async function pdfOf(page: Page, id: string) { await openFinance(page, id); return printPdf(page); }
async function createInvoice(page: Page, id: string) {
  await openFinance(page, id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); await expect(ci).toBeVisible();
  await clickCreateInvoice(page, ci); await settleAfterCreateInvoice(page); await openFinance(page, id);
  const inv = norm(await page.locator('main').innerText()).match(/INV-[A-Z0-9-]+/)?.[0]; expect(inv, 'invoice number on the Finance tab').toBeTruthy(); return inv!;
}
const ibsTab = async (page: Page, name: string) => { await page.locator('.q-tab').filter({ hasText: new RegExp(`^\\s*${name}\\s*$`, 'i') })   /* 15 Dec 2026: the tab now reads "Ready to Send" */.first().evaluate((e) => (e as HTMLElement).click()); await page.waitForTimeout(4500); };
const rowsWith = async (page: Page, inv: string) => (await page.locator('main tbody tr:visible').allInnerTexts()).map(norm).filter((r) => r.includes(inv.replace('INV-', '')));
/** Reports → IBS Batches: the Ready To Send rows of `invs`; then tick `batch` and Create Batch → the batch CSV text. */
async function ibs(page: Page, invs: string[], batch: string) {
  await page.goto(`${APP}/reports/batch-transactions`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); await ibsTab(page, 'Ready To Send');
  const ready: Record<string, string[]> = {}; for (const i of invs) ready[i] = await rowsWith(page, i);
  const row = page.locator('main tbody tr:visible').filter({ hasText: batch.replace('INV-', '') }).first(); await row.locator('.q-checkbox, [role=checkbox]').first().click(); await page.waitForTimeout(800);
  await page.locator('main thead i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await page.waitForTimeout(1200);
  const files: string[] = []; page.on('download', async (d) => { if (/\.csv$/.test(d.suggestedFilename())) { const f = test.info().outputPath(d.suggestedFilename()); await d.saveAs(f); files.push(f); } });
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Create Batch/ }).first().click(); await page.waitForTimeout(3000);
  const cf = page.locator('.q-dialog:visible'); if (await cf.count()) await cf.last().getByRole('button', { name: /create|confirm|yes|ok/i }).last().click().catch(() => {});
  for (let i = 0; i < 20 && !files.length; i++) await page.waitForTimeout(1000); await page.waitForTimeout(1500);
  return { ready, csv: files[0] ? fs.readFileSync(files[0], 'utf8') : '' };
}
/** Reports → Export Reports → Customer Invoice, Custom yesterday..tomorrow → the parsed CSV. */
async function exportInvoices(page: Page) {
  await page.goto(`${APP}/reports`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
  await page.locator('.q-tab').filter({ hasText: /Export Reports/ }).first().evaluate((e) => (e as HTMLElement).click()); await page.waitForTimeout(3000);
  const d = dlg(page); await d.locator('label').filter({ hasText: /report name/i }).first().click(); await page.waitForTimeout(1500);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /(^|\s)Customer Invoice\s*$/ }).first().click(); await page.waitForTimeout(1200); if (await page.locator('.q-menu:visible').count()) await page.keyboard.press('Escape');
  await page.locator('label:visible').filter({ hasText: /date range/i }).first().click(); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').filter({ hasText: /(^|\s)custom\s*$/i }).first().click(); await page.waitForTimeout(1500);
  const day = (k: number) => { const t = new Date(Date.now() + k * 864e5); return `${String(t.getUTCMonth() + 1).padStart(2, '0')}/${String(t.getUTCDate()).padStart(2, '0')}/${t.getUTCFullYear()}`; };
  await page.locator('.q-dialog:visible label').filter({ hasText: /start/i }).locator('input').fill(day(-1)); await page.locator('.q-dialog:visible label').filter({ hasText: /end/i }).locator('input').fill(day(1)); await page.waitForTimeout(800);
  const dl = page.waitForEvent('download', { timeout: 90_000 }); await page.locator('.q-dialog:visible button').filter({ hasText: /^\s*export\s*$/i }).click(); const x = await dl;   // step: a CSV file downloads
  const f = test.info().outputPath(x.suggestedFilename()); await x.saveAs(f); expect(x.suggestedFilename()).toMatch(/\.csv$/); return parseCsv(fs.readFileSync(f, 'utf8'));
}
function parseCsv(t: string): string[][] { const rows: string[][] = []; let r: string[] = [], c = '', q = false;
  for (let i = 0; i < t.length; i++) { const ch = t[i]; if (q) { if (ch === '"' && t[i + 1] === '"') { c += '"'; i++; } else if (ch === '"') q = false; else c += ch; } else if (ch === '"') q = true; else if (ch === ',') { r.push(c); c = ''; } else if (ch === '\n' || ch === '\r') { if (ch === '\r' && t[i + 1] === '\n') i++; r.push(c); rows.push(r); r = []; c = ''; } else c += ch; }
  if (c || r.length) { r.push(c); rows.push(r); } return rows.filter((x) => x.length > 1); }
const byInvoice = (rows: string[][], number: string) => { const h = rows[0]; return rows.slice(1).filter((r) => r[h.indexOf('InvoiceNo')] === number).map((r) => Object.fromEntries(h.map((k, i) => [k, r[i]]))); };
async function editCustomer(page: Page, id: string) { await openCustomer(page, id); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3500); return dlg(page); }
async function chooseTerm(q: Page, d: ReturnType<typeof dlg>, name: string) {
  const f = d.locator('.q-field:has(.q-field__label:text-is("Credit Terms"))').first(); await f.click(); await q.waitForTimeout(1200);
  const wheel = async (dy: number) => { const b = await q.locator('.q-menu:visible').last().boundingBox(); if (!b) return; await q.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await q.mouse.wheel(0, dy); await q.waitForTimeout(300); };
  const re = new RegExp(`^\\s*(check\\s*)?${name.replace(/ /g, '\\s*')}(\\s*Default)?\\s*$`);
  for (let i = 0; i < 80; i++) { const it = q.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); if (await it.count()) { await it.click(); await q.waitForTimeout(900); await expect(f).toContainText(name); return; } await wheel(150); }
  throw new Error('Credit Terms has no option ' + name);
}

test.describe('18 · IBS and invoice export', () => {

  test('10000853 · An estimate and invoice billed to a payer use the payer\'s IBS account and batch @c10000853', async ({ s, page }) => {
    const B = nm('BT-S19-1 Branch'), P = nm('BT-S19-1 Payer'), NB = ibsNo(1), NP = ibsNo(2); const b = await cust(s, B, { ibs: NB }); const p = await cust(s, P, { ibs: NP });
    const W = await completeJob(s, b, 'BT-S19-1 Unit', p);
    await openFinance(page, W.id); await expect(page.locator('body')).toContainText(/Complete/);   // the status badge is in the side card, outside main                                             // step 1
    const est = await printPdf(page); const remitE = col(est.items, 'r'); expect(remitE, 'the IBS remit is printed on the estimate').not.toBe(''); expect(est.text).not.toContain(NB); await stepShot(page, 2);   // step 2
    const inv = await createInvoice(page, W.id); await stepShot(page, 3);                                                                                              // steps 3–4
    const doc = await printPdf(page); expect(col(doc.items, 'b')).toContain(`${P} (IBS#: ${NP})`); expect(doc.text, 'the branch IBS number appears nowhere').not.toContain(NB); await stepShot(page, 5);   // step 5
    expect(col(doc.items, 'r'), 'the invoice remit-to is the same as the estimate\'s').toBe(remitE);
    const { ready, csv } = await ibs(page, [inv], inv); await stepShot(page, 6);                                                                                        // step 6
    expect(ready[inv].length, 'the invoice is in IBS Batches → Ready To Send').toBeGreaterThan(0); expect(ready[inv][0]).toContain(P);
    expect(csv).toMatch(new RegExp(`^${NP},${inv},`, 'm')); expect(csv).not.toContain(NB);
  });

  test('10000855 · An invoice to a payer without IBS skips IBS, even if the customer has IBS @c10000855', async ({ s, page }) => {
    const B = nm('BT-S19-2 Branch'), P = nm('BT-S19-2 Payer'), NB = ibsNo(3); const b = await cust(s, B, { ibs: NB }); const p = await cust(s, P);
    const W = await completeJob(s, b, 'BT-S19-2 Unit', p), W2 = await completeJob(s, b, 'BT-S19-2b Unit');
    await openFinance(page, W.id); await expect(page.locator('body')).toContainText(/Complete/);   // the status badge is in the side card, outside main                                             // step 1
    const inv = await createInvoice(page, W.id); await stepShot(page, 2);                                                                                              // steps 2–3
    const doc = await printPdf(page); const bt = col(doc.items, 'b'); expect(bt).toContain(P); expect(bt).not.toContain('IBS#'); expect(doc.text).not.toContain(NB); await stepShot(page, 4);   // step 4
    await openFinance(page, W2.id); await expect(page.locator('body')).toContainText(/Complete/);   // the status badge is in the side card, outside main                                            // step 5
    const inv2 = await createInvoice(page, W2.id); await stepShot(page, 6);                                                                                            // steps 6–7
    const { ready, csv } = await ibs(page, [inv, inv2], inv2); await stepShot(page, 8);                                                                                 // step 8
    expect(ready[inv2].length).toBeGreaterThan(0); expect(ready[inv].length, 'the payer invoice is in no IBS batch').toBe(0);
    expect(csv).toMatch(new RegExp(`^${NB},${inv2},`, 'm')); expect(csv).not.toContain(inv);
    await ibsTab(page, 'Sent'); expect(await rowsWith(page, inv), 'not under Sent either').toHaveLength(0);
  });

  test('10000856 · The payer\'s new IBS number reaches the estimate but not the existing invoice @c10000856', async ({ s, page }) => {
    const B = nm('BT-S19-3 Branch'), P = nm('BT-S19-3 Payer'), OLD = ibsNo(4), NEW = ibsNo(5); const b = await cust(s, B); const p = await cust(s, P, { ibs: OLD });
    const A = await completeJob(s, b, 'BT-S19-3a Unit', p); await invoiceWO(s, A.id); const E = await workOrderAt(s, b, await asset(s, b, 'BT-S19-3b Unit')); await billTo(s, E.id, p); await fixedLine(s, E.id, '100.00');
    await openCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                                        // step 1
    const d = await editCustomer(page, p); await expect(d).toBeVisible(); await stepShot(page, 2);                                                                     // step 2
    const f = d.locator('label').filter({ hasText: /^\s*IBS/ }).first().locator('input'); await f.scrollIntoViewIfNeeded(); await f.fill(NEW); await expect(f).toHaveValue(NEW); await stepShot(page, 3);   // step 3
    await d.getByRole('button', { name: /^\s*Save/ }).last().click(); await page.waitForTimeout(4000); await expect(page.locator('main')).toContainText(NEW); await stepShot(page, 4);   // step 4
    await openFinance(page, A.id); await expect(page.locator('main')).toContainText(/INV-/); await stepShot(page, 5);                                                 // step 5
    const inv = await printPdf(page); expect(col(inv.items, 'b')).toContain(`${P} (IBS#: ${OLD})`); expect(inv.text).not.toContain(NEW); const remitI = col(inv.items, 'r'); await stepShot(page, 6);   // step 6
    await openFinance(page, E.id); await expect(page.locator('main')).toContainText(/Estimate/); await stepShot(page, 7);                                             // step 7
    const est = await printPdf(page); expect(col(est.items, 'b')).toContain(`(IBS#: ${NEW})`); expect(col(est.items, 'r'), 'the IBS remit').toBe(remitI); await stepShot(page, 8);   // step 8
  });

  test('10000858 · The invoice CSV shows the payer\'s current name and the saved term and customer @c10000858', async ({ s, page }) => {
    const B = nm('BT-S19-5 Branch'), P = nm('BT-S19-5 Payer'), So = nm('BT-S19-5 Solo'); const b = await cust(s, B); const p = await cust(s, P); const so = await cust(s, So);
    const A = await completeJob(s, b, 'BT-S19-5a Unit', p); await invoiceWO(s, A.id); const Bj = await completeJob(s, so, 'BT-S19-5b Unit'); await invoiceWO(s, Bj.id);
    let d = await editCustomer(page, p); await expect(page.locator('main')).toContainText(P); await stepShot(page, 1);                                                // steps 1–2
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(`${P} Renamed`); await expect(d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input')).toHaveValue(`${P} Renamed`); await stepShot(page, 3);   // step 3
    await chooseTerm(page, d, 'Net 15'); await stepShot(page, 4);                                                                                                      // step 4
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3500); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await expect(page.locator('main')).toContainText(`${P} Renamed`); await stepShot(page, 5);   // step 5
    d = await editCustomer(page, b); await expect(page.locator('main')).toContainText(B); await stepShot(page, 6);                                                    // steps 6–7
    await d.locator('label').filter({ hasText: /^\s*Name/ }).locator('input').fill(`${B} Renamed`); await stepShot(page, 8);                                           // step 8
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(3500); await expect(page.locator('main')).toContainText(`${B} Renamed`); await stepShot(page, 9);   // step 9
    const rows = await exportInvoices(page); await stepShot(page, 10);                                                                                                  // step 10
    expect(rows[0][rows[0].length - 1]).toBe('Service Customer'); await stepShot(page, 11);                                                                              // step 11
    const a = byInvoice(rows, A.number), c = byInvoice(rows, Bj.number); expect(a.length).toBeGreaterThan(0); expect(c.length).toBeGreaterThan(0);
    for (const r of a) { expect(r.Customer).toBe(`${P} Renamed`); expect(r.Terms).toBe('COD'); expect(r['Service Customer']).toBe(B); }
    for (const r of c) { expect(r.Customer).toBe(So); expect(r['Service Customer']).toBe(''); }
  });

  test('10001756 · Invoice CSV export keeps long and unusual customer names whole in their cells @c10001756', async ({ s, page }) => {
    const LONG = nm('BT-S19-6 Northern Plains Heavy Truck and Trailer Repair Services West'), SYM = nm('BT-S19-6 Symbols A&B O\'Neil <Parts> "Fleet"'), P = nm('BT-S19-6 Payer');
    const l = await cust(s, LONG); const y = await cust(s, SYM); const p = await cust(s, P);
    const A = await completeJob(s, l, 'BT-S19-6a Unit', p); await invoiceWO(s, A.id); const Bj = await completeJob(s, y, 'BT-S19-6b Unit', p); await invoiceWO(s, Bj.id);
    const rows = await exportInvoices(page); await stepShot(page, 1);                                                                                                  // step 1
    const a = byInvoice(rows, A.number), b = byInvoice(rows, Bj.number); expect(a.length).toBeGreaterThan(0); expect(b.length).toBeGreaterThan(0); await stepShot(page, 2);   // step 2
    for (const r of a) { expect(r.Customer).toBe(P); expect(r['Service Customer']).toBe(LONG); }
    for (const r of b) { expect(r.Customer).toBe(P); expect(r['Service Customer'], 'the symbols as typed, not codes').toBe(SYM); }
    const n = rows[0].length; for (const r of rows.slice(1).filter((x) => x[0] === A.number || x[0] === Bj.number)) expect(r.length, 'no name split across cells').toBe(n);
  });
});

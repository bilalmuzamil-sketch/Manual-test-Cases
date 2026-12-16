// relday.spec.ts — 16 Dec 2026, Bill To RELEASE DAY on Staging (app.staging.shopview.com, v26.50.2-abda213): the run 62 items titled "Staging - …"
// that waited for Bill To to reach Staging (QA lead 16 Dec: "make sure that you also run the tests which were waiting for bill to be deployed on staging").
// Each test follows its TMS case's steps on screen, at "Staging Heavy Duty - 9919", browser on America/Edmonton (TZ env), and RECORDS what it sees:
// one picture per step (/tmp/claude-0/stg-relday-pics/<item>/<step>.png, DPR 2) + facts.json. It asserts nothing — the verdict is made by a person
// from the pictures against the case's Expected and the saved before-values (stg/BEFORE-VALUES-STAGING.md, stg/before-2026-12-09/). Rule 12.
// Records: the before-release records "Test-SV-12289 …" (9 Dec) and, where a case makes its own, new ones named the same way. Sign-in: the suite's boot
// (one admin quick-login per run — never run while another admin session is in use). Run one test: --grep @i<item>.
import { test } from '../../e2e/fixtures/test.js';
import { call, view, customer, setCustomer, contact, workOrder, billTo, fixedLine, completeLines, invoiceExact, makeComplete, EXEMPT } from '../../e2e/fixtures/api.js';
import { openCustomer, openJob, dlg, menuItems, norm, woBillTo, settleAfterCreateInvoice, saveCustomerWindow } from '../../e2e/fixtures/ui.js';
import { openFinance, printPdf, blockOf } from '../../e2e/fixtures/pdf.js';
import { APP } from '../../e2e/fixtures/boot.js';
import fs from 'fs';
import { execFileSync } from 'child_process';
import type { Page } from 'playwright/test';

const OUT = process.env.RD_OUT || '/tmp/claude-0/stg-relday-pics/';
const facts: Record<string, any> = {};
const hm = () => new Date().toISOString().slice(11, 16);
function F(item: string, k: string, v: unknown) { (facts[item] ||= {})[k] = v; fs.mkdirSync(OUT + item, { recursive: true }); fs.writeFileSync(`${OUT}${item}/facts.json`, JSON.stringify(facts[item], null, 1)); }
async function shot(page: Page, item: string, tag: string) { fs.mkdirSync(OUT + item, { recursive: true }); await page.screenshot({ path: `${OUT}${item}/${tag}.png`, timeout: 15000 }).catch(() => {}); }
async function guard(item: string, page: Page, fn: () => Promise<void>) {
  const prev = fs.existsSync(`${OUT}${item}/facts.json`) ? JSON.parse(fs.readFileSync(`${OUT}${item}/facts.json`, 'utf8')) : {}; facts[item] = { ...prev, run: (prev.run || 0) + 1 };
  F(item, 'start', hm()); F(item, 'version', await page.evaluate(() => (document.querySelector('meta[name=app-version]') as HTMLMetaElement | null)?.content).catch(() => null));
  try { await fn(); } catch (e) { F(item, 'ERROR', String((e as Error)?.stack || e).slice(0, 900)); await shot(page, item, 'zz-error'); }
  for (let i = 0; i < 2; i++) await page.keyboard.press('Escape').catch(() => {});
  F(item, 'end', hm());
}
const toasts = async (page: Page) => (await page.locator('.q-notification:visible').allInnerTexts().catch(() => [])).map(norm);
const mainText = async (page: Page) => norm(await page.locator('main').innerText().catch(() => ''));
async function woId(s: any, num: string) { const r = await call(s, `/api/work-orders?search=${num.split('-')[1]}&pagination%5BrowsPerPage%5D=10`); const rows: any[] = r.j?.data?.work_orders || r.j?.data?.collection || []; return rows.find((x) => x.number === num)?.id as string | undefined; }
async function custId(s: any, name: string) { const r = await call(s, `/api/customers?search=${encodeURIComponent(name)}&pagination%5BrowsPerPage%5D=25`); const rows: any[] = r.j?.data?.collection || []; return rows.find((c) => String(c.name).trim() === name)?.id as string | undefined; }
function savePdf(item: string, tag: string, bytes: Buffer) { const f = `${OUT}${item}/${tag}`; fs.writeFileSync(f + '.pdf', bytes);
  try { execFileSync('pdftotext', ['-layout', f + '.pdf', f + '.txt']); execFileSync('pdftoppm', ['-r', '110', '-png', '-f', '1', '-l', '1', '-singlefile', f + '.pdf', f]); } catch { /* text only */ }
  return fs.existsSync(f + '.txt') ? fs.readFileSync(f + '.txt', 'utf8') : ''; }
async function pdfFacts(page: Page, item: string, tag: string) { const p = await printPdf(page); const txt = savePdf(item, tag, p.bytes);
  return { customerBlock: blockOf(p.items, 'c'), billToBlock: blockOf(p.items, 'b'), remitBlock: blockOf(p.items, 'r'), customerHeading: p.items.some((i) => /^customer$/i.test(i.str.trim())), text: txt.replace(/\s+/g, ' ').slice(0, 1800) }; }
async function toSummary(page: Page) { await page.locator('main').getByText(/^\s*SUMMARY\s*$/i).first().scrollIntoViewIfNeeded().catch(() => {}); await page.waitForTimeout(1200); }
async function toTop(page: Page) { await page.evaluate(() => { window.scrollTo(0, 0); document.querySelectorAll('*').forEach((e) => { if ((e as HTMLElement).scrollTop) (e as HTMLElement).scrollTop = 0; }); }).catch(() => {}); await page.waitForTimeout(800); }
const summary = (t: string) => (t.match(/SUMMARY (.*?)(By authorizing|$)/i) || [])[1]?.slice(0, 500) || '';
async function tab(page: Page, cid: string, t: string) { await openCustomer(page, cid); await page.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await page.waitForTimeout(4500); }
const tableRows = (page: Page) => page.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
const heads = (page: Page) => page.locator('main thead th:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\b(arrow_drop_up|arrow_drop_down)\b/g, '').replace(/\s+/g, ' ').trim()));
const ticks = (d: ReturnType<typeof dlg>) => d.locator('.q-checkbox').evaluateAll((es) => es.map((e) => ({ t: ((e.closest('.q-item, tr') as HTMLElement) || (e as HTMLElement)).innerText.replace(/\s+/g, ' ').trim().slice(0, 120), on: e.getAttribute('aria-checked') === 'true' })));
async function closeDlg(page: Page) { const d = dlg(page); await d.locator('button, i').filter({ hasText: /^\s*(close|Close|Cancel)\s*$/ }).first().click().catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(1800); return page.locator('.q-dialog:visible').count(); }
const changeBtn = (page: Page) => page.locator('[data-test-id=customer_card_change_action]').first();
async function hoverCard(page: Page, name: string) { await page.locator(`text=${name}`).first().hover().catch(() => {}); await page.waitForTimeout(900); }
const cardOrder = (page: Page) => page.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]').evaluate((c) =>
  [...c.querySelectorAll('label, .text-caption, .q-field__label, span, div')].filter((e) => !e.children.length).map((e) => (e as HTMLElement).innerText.trim()).filter((t) => /^(Contact|Phone|Authorizer|Bill To|IBS#?)$/.test(t))).catch(() => [] as string[]);
const cardText = (page: Page) => page.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]').innerText().then(norm).catch(() => '');
async function billToState(page: Page) { const b = woBillTo(page); return { text: norm(await b.textContent().catch(() => '')), locked: await page.locator('[data-test-id=button_bill_to_locked]').count(), dropdown: /arrow_drop_down/.test(await b.innerText().catch(() => '')) }; }
async function finMenu(page: Page) { await page.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await page.waitForTimeout(1500); return menuItems(page); }
/** The customer card shows Address, Phone, Website and IBS only for a customer WITH an address (CustomerLeftSection: address_1||address_2||city||state —
 *  same code on the QA build of 10 Dec, not Bill To). Release-day customers made on 9 Dec without one can never show them: our data (Rule 140), repaired
 *  on screen (Rule 107) with Address 1 "1 Test Street", City "Calgary", as every seeded customer. */
async function addAddress(page: Page, s: any, I: string, cid: string) { const cv0 = (await call(s, '/api/customers/view/' + cid)).j?.data; const had = JSON.stringify(cv0).match(/"address_1":"([^"]+)"/)?.[1]; if (had) { F(I, 'addressAlready', had); return; }
  const d0 = await editCustomer(page, cid); await shot(page, I, 's0-edit-before-address');
  await d0.locator('label').filter({ hasText: /^\s*Address( 1| Line 1)?\s*$/i }).locator('input').first().fill('1 Test Street').catch(() => {}); await page.waitForTimeout(1500); await page.keyboard.press('Escape').catch(() => {});
  await d0.locator('label').filter({ hasText: /^\s*City\s*$/ }).locator('input').first().fill('Calgary').catch(() => {}); await page.waitForTimeout(800); await shot(page, I, 's0-address-typed');
  await saveCustomerWindow(page); await page.waitForTimeout(1500); const cv = (await call(s, '/api/customers/view/' + cid)).j?.data; F(I, 'addressAdded', JSON.stringify(cv).match(/"address_1":"?([^",]*)"?,/)?.[1] || null); }
async function editCustomer(page: Page, cid: string) { await openCustomer(page, cid); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3500); return dlg(page); }
async function createInvoiceOnScreen(page: Page, item: string, id: string, tagWindow: string) {
  await openFinance(page, id); const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); if (!(await ci.count())) return { created: false, why: 'no Create Invoice button' };
  await ci.click(); await page.waitForTimeout(6000); await shot(page, item, tagWindow); await settleAfterCreateInvoice(page); await openFinance(page, id);
  return { created: true, number: (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0] };
}
function parseCsv(t: string): string[][] { const rows: string[][] = []; let r: string[] = [], c = '', q = false;
  for (let i = 0; i < t.length; i++) { const ch = t[i]; if (q) { if (ch === '"' && t[i + 1] === '"') { c += '"'; i++; } else if (ch === '"') q = false; else c += ch; } else if (ch === '"') q = true; else if (ch === ',') { r.push(c); c = ''; } else if (ch === '\n' || ch === '\r') { if (ch === '\r' && t[i + 1] === '\n') i++; r.push(c); rows.push(r); r = []; c = ''; } else c += ch; }
  if (c || r.length) { r.push(c); rows.push(r); } return rows.filter((x) => x.length > 1); }
/** Reports → Export Reports → Report Name "Customer Invoice" → Date range "Custom" (Start, End as MM/DD/YYYY) → Export. Returns the saved file + rows. */
async function exportCsv(page: Page, item: string, tag: string, start: string, end: string) {
  await page.goto(`${APP}/reports`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
  await page.locator('.q-tab').filter({ hasText: /Export Reports/ }).first().evaluate((e) => (e as HTMLElement).click()); await page.waitForTimeout(3000);
  const d = dlg(page); await d.locator('label').filter({ hasText: /report name/i }).first().click(); await page.waitForTimeout(1500);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /(^|\s)Customer Invoice\s*$/ }).first().click(); await page.waitForTimeout(1200); if (await page.locator('.q-menu:visible').count()) await page.keyboard.press('Escape');
  await page.locator('label:visible').filter({ hasText: /date range/i }).first().click(); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').filter({ hasText: /(^|\s)custom\s*$/i }).first().click(); await page.waitForTimeout(1500);
  await page.locator('.q-dialog:visible [data-test-id=date_input_range_start]').fill(start); await page.locator('.q-dialog:visible [data-test-id=date_input_range_end]').fill(end); await page.keyboard.press('Tab').catch(() => {}); await page.waitForTimeout(1000);
  F(item, tag + '-dates', { start: await page.locator('.q-dialog:visible [data-test-id=date_input_range_start]').inputValue().catch(() => null), end: await page.locator('.q-dialog:visible [data-test-id=date_input_range_end]').inputValue().catch(() => null) });
  await shot(page, item, tag + '-window');
  const dl = page.waitForEvent('download', { timeout: 90_000 }); await page.locator('.q-dialog:visible button').filter({ hasText: /^\s*export\s*$/i }).click(); const x = await dl;
  const f = `${OUT}${item}/${tag}-${x.suggestedFilename()}`; await x.saveAs(f); await page.waitForTimeout(1500); await shot(page, item, tag + '-downloaded');
  return { file: f, name: x.suggestedFilename(), rows: parseCsv(fs.readFileSync(f, 'utf8')) };
}
const edmToday = () => { const p = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Edmonton', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); return p; }; // YYYY-MM-DD
const mdy = (iso: string) => `${iso.slice(5, 7)}/${iso.slice(8, 10)}/${iso.slice(0, 4)}`;
async function salesByCustomer(page: Page, item: string, tag: string, day: string, cid?: string) {
  await page.goto(`${APP}/reports/sales-by-customer?dateRange=custom&dateRange=${day}&dateRange=${day}${cid ? '&customerIds=' + cid : ''}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(9000);
  const body = norm(await page.locator('main').innerText().catch(() => '')); await shot(page, item, tag);
  const rows = await page.locator('main tr:visible').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)).catch(() => [] as string[]);
  return { url: page.url(), chips: (body.match(/Date: [^]*?(?=Customer arrow|$)/) || [''])[0].slice(0, 300), rows: rows.slice(0, 60), body: body.slice(0, 1500) };
}

test.describe('Bill To release day on Staging', () => {

  test('i296731 · invoice from before the release prints no Customer block @i296731', async ({ s, page }) => { const I = 'i296731'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43576'))!; F(I, 'wo', id); await openFinance(page, id); const t = await mainText(page); F(I, 's1', { invoice: t.match(/INV-[A-Z0-9-]+/)?.[0], total: summary(t) }); await shot(page, I, 's1-finance');
    await page.locator('main').getByText(/^\s*ADDRESSES\s*$/i).first().scrollIntoViewIfNeeded().catch(() => {}); await page.waitForTimeout(1000); await shot(page, I, 's2a-address-row');
    F(I, 's2', await pdfFacts(page, I, 's2-pdf')); }); });

  test('i296748 · self-billed send window ticks the same contacts @i296748', async ({ s, page }) => { const I = 'i296748'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43600'))!; F(I, 'wo', id); await openFinance(page, id); F(I, 's3', (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0]); await shot(page, I, 's3-finance');
    await page.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await page.waitForTimeout(3500); const d = dlg(page);
    F(I, 's4', { title: norm(await d.innerText()).slice(0, 700), ticks: await ticks(d) }); await shot(page, I, 's4-window');
    F(I, 's6', { dialogsOpenAfterClose: await closeDlg(page), toasts: await toasts(page) }); await shot(page, I, 's6-closed'); }); });

  test('i296758 · payments and credits from before the release stay @i296758', async ({ s, page }) => { const I = 'i296758'; await guard(I, page, async () => {
    const w1 = (await woId(s, 'S2-43577'))!, w2 = (await woId(s, 'S2-43585'))!; F(I, 'wo', { w1, w2 });
    await openFinance(page, w1); await toSummary(page); F(I, 's1', { summary: summary(await mainText(page)), toasts: await toasts(page), warn: ((await mainText(page)).match(/(warning|error|refus|cannot)[^.]{0,80}/i) || [])[0] || null }); await shot(page, I, 's1-wo1-summary');
    await openFinance(page, w2); await toSummary(page); F(I, 's2', { summary: summary(await mainText(page)) }); await shot(page, I, 's2a-wo2-summary');
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-10 Customer'))!; await tab(page, cid, 'Invoices'); F(I, 's2b', { heads: await heads(page), rows: (await tableRows(page)).slice(0, 12) });
    const cr = page.locator('main tbody tr:visible').filter({ hasText: /CM2-4788/ }).first(); if (await cr.count()) await cr.scrollIntoViewIfNeeded().catch(() => {}); await shot(page, I, 's2b-customer-invoices-tab');
    F(I, 's3', await salesByCustomer(page, I, 's3-sales-by-customer', '2026-12-09', cid)); }); });

  test('i296813 · ShopView side of the invoice sent to QuickBooks before the release @i296813', async ({ s, page }) => { const I = 'i296813'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43583'))!; F(I, 'wo', id); await openFinance(page, id); const t = await mainText(page); F(I, 's1', { invoice: t.match(/INV-[A-Z0-9-]+/)?.[0], billTo: (t.match(/BILL TO (.{0,80})/) || [])[1], summary: summary(t) }); await shot(page, I, 's1-finance');
    await toSummary(page); await shot(page, I, 's1b-summary'); }); });

  test('i296819 · a credit from a payer invoice reaches AccountingHub under the payer @i296819', async ({ s, page }) => { const I = 'i296819'; await guard(I, page, async () => {
    const R = facts[I].records || {}; const stamp = String(Date.now() % 100000);
    if (!R.wo) { const FL = `ZZAUTOTEST BT-S18-5 Fleet ${stamp}`, PY = `ZZAUTOTEST BT-S18-5 Payer ${stamp}`;
      const f = await customer(s, FL, null, { shop_supplies_charge: 0 }); await setCustomer(s, f, FL, { shop_supplies_charge: 0 }, EXEMPT); const p = await customer(s, PY, null, { shop_supplies_charge: 0 }); await setCustomer(s, p, PY, { shop_supplies_charge: 0 }, EXEMPT);
      await contact(s, p, 'BT-S18-5', 'Payer Contact'); const w = await workOrder(s, f, 'BT-S18-5 Unit ' + stamp); await billTo(s, w.id, p); await fixedLine(s, w.id, '100.00'); await completeLines(s, w.id); const inv = await invoiceExact(s, w.id, '100.00');
      Object.assign(R, { FL, PY, f, p, wo: w.id, number: w.number, inv }); F(I, 'records', R); }
    const v = await view(s, R.wo); F(I, 'pre', { number: v.display_number, status: v.status, billTo: v.bill_to_company_name, total: v.total, balance: v.invoice_balance });
    const tail = String(v.display_number).split('-').pop(); let seen = 0;   // precondition: the invoice already shows in AccountingHub
    for (let t = 0; t < 16 && !seen; t++) { await page.goto(`${APP}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000); seen = await page.locator('main tbody tr').filter({ hasText: `S-${tail}` }).count(); if (!seen) await page.waitForTimeout(25000); }
    F(I, 'preAH', { seen, rows: (await page.locator('main tbody tr').filter({ hasText: `S-${tail}` }).allInnerTexts()).map(norm) }); await shot(page, I, 's0-ah-invoice-listed');
    await openFinance(page, R.wo); F(I, 's1', summary(await mainText(page))); await shot(page, I, 's1-finance');
    if (!R.credited) { F(I, 's2menu', await finMenu(page)); await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Issue Credit\s*$/ }).first().click(); await page.waitForTimeout(3000); const d = dlg(page);
      F(I, 's2window', norm(await d.innerText()).slice(0, 700)); await d.getByText('Parts are being returned').click().catch(() => {}); await page.waitForTimeout(1500);
      await d.locator('input[aria-label="Amount"]').first().fill('20.00'); await d.locator('textarea[aria-label="Reason"]').first().fill('ZZAUTOTEST Bill To credit').catch(() => {}); await page.waitForTimeout(800); await shot(page, I, 's2a-credit-window');
      await d.locator('button:enabled').filter({ hasText: /^\s*(Issue Credit|Issue|Save|Create|Submit|Confirm)\s*$/i }).last().click(); await page.waitForTimeout(6000); F(I, 's2toasts', await toasts(page)); R.credited = hm(); F(I, 'records', R); }
    await openFinance(page, R.wo); F(I, 's2', { text: ((await mainText(page)).match(/.{0,80}(Credit|CM2-)\S*.{0,120}/i) || [''])[0] }); await shot(page, I, 's2b-finance-after-credit');
    const ahCust = async (name: string) => { await page.goto(`${APP}/accounting/sales/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000); await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(5000);
      const n = await page.locator('main tbody tr').filter({ hasText: name }).count(); if (!n) return { found: false, list: (await mainText(page)).slice(0, 500) };
      await page.locator('main tbody tr').filter({ hasText: name }).first().click(); await page.waitForTimeout(8000); const t = await mainText(page); return { found: true, url: page.url(), open: (t.match(/Open balance (\$[\d,.]+)/) || [])[1], history: (t.split(/DATE TYPE REFERENCE AMOUNT BALANCE STATUS/i)[1] || t).trim().slice(0, 900) }; };
    let pay: any = {}; for (let t = 0; t < 12; t++) { pay = await ahCust(R.PY); if (pay.found && /Credit/i.test(pay.history || '') && pay.history.includes(tail!)) break; await page.waitForTimeout(40000); }
    F(I, 's3', pay); await page.locator('main').getByText(/Transaction History/i).first().scrollIntoViewIfNeeded().catch(() => {}); await shot(page, I, 's3-ah-payer');
    F(I, 's4', await ahCust(R.FL)); await shot(page, I, 's4-ah-fleet'); }); });

  test('i296828 · invoice from before the release reads the current IBS number @i296828', async ({ s, page }) => { const I = 'i296828'; await guard(I, page, async () => {
    const cid = (await custId(s, 'Test-SV-12289 BT-S19-4 Fleet'))!; F(I, 'cust', cid); const was = (await call(s, '/api/customers/view/' + cid)).j?.data; F(I, 'pre', { ibs: was?.ibs ?? was?.company?.ibs ?? JSON.stringify(was).match(/"ibs":"?([^",]*)/)?.[1] });
    // The customer card shows its Website/IBS rows only for a customer with an address (CustomerLeftSection: q = address_1||address_2||city||state —
    // the same code on the QA build of 10 Dec, not Bill To). "Test-SV-12289 BT-S19-4 Fleet" was made without one, so the card can never show IBS:
    // our data, not the product (Rule 140). Precondition repaired on screen (Rule 107): Address 1 "1 Test Street", City "Calgary", as every seeded customer.
    if (process.env.RD_ADDR) { const d0 = await editCustomer(page, cid); await shot(page, I, 's0-edit-before-address');
      await d0.locator('label').filter({ hasText: /^\s*Address( 1| Line 1)?\s*$/i }).locator('input').first().fill('1 Test Street').catch(() => {}); await page.waitForTimeout(1500); await page.keyboard.press('Escape').catch(() => {});
      await d0.locator('label').filter({ hasText: /^\s*City\s*$/ }).locator('input').first().fill('Calgary').catch(() => {}); await page.waitForTimeout(800); await shot(page, I, 's0-address-typed');
      await saveCustomerWindow(page); await page.waitForTimeout(1500); const cv = (await call(s, '/api/customers/view/' + cid)).j?.data; F(I, 'addressAdded', JSON.stringify(cv).match(/"address_1":"?([^",]*)"?,/)?.[1] || null); }
    await openCustomer(page, cid); F(I, 's1', (await mainText(page)).slice(0, 300)); await shot(page, I, 's1-customer-page');
    let d = await editCustomer(page, cid); await shot(page, I, 's2-edit-window'); const ibs = d.locator('label').filter({ hasText: /^\s*IBS/ }).locator('input').first();
    F(I, 's3before', await ibs.inputValue().catch(() => null)); await ibs.fill('1228905'); await page.waitForTimeout(800); F(I, 's3', await ibs.inputValue().catch(() => null)); await shot(page, I, 's3-ibs-new');
    await saveCustomerWindow(page); await page.waitForTimeout(2000); await openCustomer(page, cid); F(I, 's4', ((await mainText(page)).match(/IBS#?:? ?\S*/) || [])[0] || (await mainText(page)).slice(0, 400)); await shot(page, I, 's4-card');
    const w = (await woId(s, 'S2-43582'))!; await openFinance(page, w); F(I, 's5', (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0]); await shot(page, I, 's5-finance');
    F(I, 's6', await pdfFacts(page, I, 's6-pdf'));
    d = await editCustomer(page, cid); const ibs2 = d.locator('label').filter({ hasText: /^\s*IBS/ }).locator('input').first(); await ibs2.fill('1228904'); await saveCustomerWindow(page); await page.waitForTimeout(1500);   // put the precondition back for the next tester
    await openCustomer(page, cid); F(I, 'restored', JSON.stringify((await call(s, '/api/customers/view/' + cid)).j?.data).match(/"ibs":"?([^",]*)/)?.[1] || null); }); });

  test('i296851b · the $40 store credit on BT-REL-3 Fleet @i296851b', async ({ s, page }) => { const I = 'i296851'; facts[I] = JSON.parse(fs.readFileSync(`${OUT}${I}/facts.json`, 'utf8'));
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-3 Fleet'))!; await tab(page, cid, 'Invoices'); F(I, 's7b', { heads: await heads(page), rows: (await tableRows(page)).slice(0, 8) }); await shot(page, I, 's7b-customer-invoices-tab'); });

  test('i296819b · the credit on the payer in ShopView @i296819b', async ({ s, page }) => { const I = 'i296819'; const R = JSON.parse(fs.readFileSync(`${OUT}${I}/facts.json`, 'utf8')).records; facts[I] = JSON.parse(fs.readFileSync(`${OUT}${I}/facts.json`, 'utf8'));
    await tab(page, R.p, 'Invoices'); F(I, 's2b', { heads: await heads(page), rows: (await tableRows(page)).slice(0, 8) }); await shot(page, I, 's2c-payer-invoices-tab'); });

  test('i296829 · export of invoices from before the release @i296829', async ({ page }) => { const I = 'i296829'; await guard(I, page, async () => {
    const x = await exportCsv(page, I, 's1', '03/03/2022', '03/03/2022'); F(I, 's1', { name: x.name, file: x.file, head: x.rows[0], n: x.rows.length - 1, rows: x.rows.slice(1) }); }); });

  test('i296845 · asset Work Orders tab adds the earlier owner @i296845', async ({ s, page }) => { const I = 'i296845'; await guard(I, page, async () => {
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-5 New Owner'))!; F(I, 'cust', cid); await tab(page, cid, 'Assets'); await shot(page, I, 's0-assets-tab');
    await page.locator('main tbody tr:visible, main .q-item:visible').filter({ hasText: 'TESTSV12289REL5B' }).first().click(); await page.waitForTimeout(5000); F(I, 'assetUrl', page.url());
    await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Work Orders/ }).first().click(); await page.waitForTimeout(6000); F(I, 'tabUrl', page.url());
    if (/status=[^&]*imported/i.test(page.url())) { F(I, 'statusFilterLeftByOthers', page.url()); await shot(page, I, 's0b-status-imported-left-by-another-test');   // L0813: the tab remembers the Status filter per user — cleared the tester's way (the chip's cancel cross)
      await page.locator('main').getByRole('button', { name: /^Status/ }).first().click(); await page.waitForTimeout(1500);
      await page.locator('.q-menu:visible').last().getByText(/^\s*Imported\s*$/).first().click(); await page.waitForTimeout(1500); await page.mouse.click(1000, 700); await page.waitForTimeout(5000); F(I, 'statusCleared', page.url()); }
    F(I, 's1', { heads: await heads(page), rows: await tableRows(page), chip: norm(await page.locator('main').getByRole('button', { name: /^Customer:/ }).first().innerText().catch(() => '')), status: norm(await page.locator('main').getByRole('button', { name: /^Status/ }).first().innerText().catch(() => '')) }); await shot(page, I, 's1-work-orders-tab');
    await page.locator('main').getByRole('button', { name: /^Customer:/ }).first().click(); await page.waitForTimeout(2000);
    F(I, 's3', (await page.locator('.q-menu:visible').last().innerText().catch(() => '')).split('\n').map((x) => x.trim()).filter(Boolean)); await shot(page, I, 's3-customer-filter'); }); });

  test('i296847 · invoice CSV gains a last Service Customer column @i296847', async ({ s, page }) => { const I = 'i296847'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43591'))!; const v = await view(s, id); F(I, 'pre', { id, status: v.status, invoiced: v.is_invoice_created, customer: v.company_name, total: v.total });
    await openFinance(page, id); F(I, 's1', { createInvoice: await page.locator('button:visible', { hasText: 'Create Invoice' }).count(), summary: summary(await mainText(page)) }); await shot(page, I, 's1-finance');
    if (!v.is_invoice_created) F(I, 's2', await createInvoiceOnScreen(page, I, id, 's2a-after-create-invoice')); await shot(page, I, 's2-invoiced');
    const v2 = await view(s, id); F(I, 's2read', { status: v2.status, invoiced: v2.is_invoice_created, number: v2.display_number, total: v2.total });
    const day = mdy(edmToday()); const x = await exportCsv(page, I, 's3', day, day); const h = x.rows[0]; F(I, 's3', { name: x.name, file: x.file, head: h, mine: x.rows.slice(1).filter((r) => r[h.indexOf('InvoiceNo')] === 'S2-43591') }); }); });

  test('i296848 · invoice keeps its saved phone, an older one prints the new @i296848', async ({ s, page }) => { const I = 'i296848'; await guard(I, page, async () => {
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-8 Solo'))!; const R = facts[I].records || { cid }; const cv = (await call(s, '/api/customers/view/' + cid)).j?.data; F(I, 'prePhone', JSON.stringify(cv).match(/"telephone":"?([^",]*)/)?.[1]);
    F(I, 'design', (await call(s, '/api/organizations/invoice-settings/view')).j?.data?.documentDesign); if (process.env.RD_ADDR) await addAddress(page, s, I, cid);
    if (!R.b) { const w = await workOrder(s, cid, 'BT-REL-8b Unit ' + (Date.now() % 100000)); await makeComplete(s, w.id); R.b = w.id; R.bnum = w.number; F(I, 'records', R); }
    if (!(await view(s, R.b)).is_invoice_created) F(I, 'pre8b', await createInvoiceOnScreen(page, I, R.b, 'pre-8b-after-create-invoice'));
    const vb = await view(s, R.b); F(I, 'pre8bRead', { number: vb.display_number, invoiced: vb.is_invoice_created, total: vb.total }); R.bnum = vb.display_number; F(I, 'records', R);
    const phone = async (digits: string, tag: number) => { await openCustomer(page, cid); await shot(page, I, `s${tag}-customer-page`); const d = await editCustomer(page, cid); await shot(page, I, `s${tag + 1}-edit-window`);
      const inp = d.locator('label').filter({ hasText: /Phone/i }).locator('input').first(); await inp.click(); await inp.fill(''); await inp.pressSequentially(digits, { delay: 40 }); await page.waitForTimeout(800);
      const val = await inp.inputValue().catch(() => null); await shot(page, I, `s${tag + 2}-phone-typed`); await saveCustomerWindow(page); await page.waitForTimeout(1500); await openCustomer(page, cid);
      const card = await mainText(page); await shot(page, I, `s${tag + 3}-card`); return { typed: val, card: (card.match(/\(\d{3}\) ?\d{3} ?-? ?\d{4}/) || [])[0] }; };
    F(I, 's1to4', await phone('4035550199', 1));
    const a = (await woId(s, 'S2-43588'))!; await openFinance(page, a); F(I, 's5', (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0]); await shot(page, I, 's5-8a-finance'); F(I, 's6', await pdfFacts(page, I, 's6-8a-pdf'));
    await openFinance(page, R.b); F(I, 's7', (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0]); await shot(page, I, 's7-8b-finance'); F(I, 's8', await pdfFacts(page, I, 's8-8b-pdf'));
    F(I, 's9to12', await phone('4035550101', 9)); }); });

  test('i296849 · existing work orders and part sales show Bill To This customer @i296849', async ({ s, page }) => { const I = 'i296849'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43590'))!; F(I, 'wo', id); await openJob(page, id); F(I, 's1', (await mainText(page)).slice(0, 200)); await shot(page, I, 's1-work-order');
    const exp = page.locator('text=Authorizer').first(); if (!(await exp.isVisible().catch(() => false))) { await page.locator('i:visible').filter({ hasText: /^(expand_more|keyboard_arrow_down)$/ }).first().click().catch(() => {}); await page.waitForTimeout(1500); }
    F(I, 's2', { order: await cardOrder(page), billTo: await billToState(page), card: await cardText(page) }); await woBillTo(page).scrollIntoViewIfNeeded().catch(() => {}); await shot(page, I, 's2-customer-card');
    await page.locator('.q-tab', { hasText: 'Finance' }).first().click(); await page.waitForTimeout(5000); await toSummary(page); F(I, 's3', summary(await mainText(page))); await shot(page, I, 's3-estimate-summary');
    // part sale P2-2591: found through the app's own list call, else the top search
    let ps: string | undefined; for (const u of ['/api/part-sales?search=2591&pagination%5BrowsPerPage%5D=10', '/api/part-sales?search=P2-2591']) { const r = await call(s, u); const rows: any[] = r.j?.data?.partSales || r.j?.data?.part_sales || r.j?.data?.collection || []; const x = Array.isArray(rows) ? rows.find((y) => JSON.stringify(y).includes('P2-2591')) : null; if (Array.isArray(rows) && rows[0]) F(I, 'psSample', JSON.stringify(rows[0]).slice(0, 300)); F(I, 'psLookup:' + u, { status: r.status, keys: Object.keys(r.j?.data || {}).slice(0, 8), hit: !!x }); if (x) { ps = x.id; break; } }
    if (!ps) { await page.locator('header input, input[placeholder*="Search"]').first().click().catch(() => {}); await page.keyboard.type('P2-2591', { delay: 50 }); await page.waitForTimeout(4000); await shot(page, I, 's4a-search');
      await page.locator('.q-menu:visible .q-item, [role=listbox] [role=option], .q-dialog:visible .q-item').filter({ hasText: 'P2-2591' }).first().click().catch(() => {}); await page.waitForTimeout(5000); ps = page.url().match(/part-sale\/([0-9a-f-]{36})/)?.[1]; }
    F(I, 'ps', ps); if (ps) { await openJob(page, ps, true); const t = await mainText(page); F(I, 's4', { url: page.url(), total: (t.match(/Total:? ?\$[\d,.]+/g) || []).slice(0, 4), text: t.slice(0, 600) }); await shot(page, I, 's4-part-sale');
      F(I, 's5', { order: await cardOrder(page), billTo: await billToState(page), card: await cardText(page) }); await woBillTo(page).scrollIntoViewIfNeeded().catch(() => {}); await shot(page, I, 's5-part-sale-card');
      await page.locator('.q-tab', { hasText: 'Finance' }).first().click(); await page.waitForTimeout(5000); await toSummary(page); const ft = await mainText(page); F(I, 's4fin', { summary: summary(ft), totals: (ft.match(/Total:? ?\$[\d,.]+/g) || []).slice(0, 4) }); await shot(page, I, 's4b-part-sale-finance'); } }); });

  test('i296850 · older invoices keep totals, balances and documents @i296850', async ({ s, page }) => { const I = 'i296850'; await guard(I, page, async () => {
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-2 Fleet'))!; F(I, 'cust', cid); await tab(page, cid, 'Invoices'); F(I, 's1', { heads: await heads(page), rows: (await tableRows(page)).filter((r) => /43586/.test(r)) }); await shot(page, I, 's1-invoices-tab');
    await page.goto(`${APP}/reports/ar-aging-summary?asOfDate=2026-12-09&customerIds=${cid}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(9000); const t = await mainText(page);
    F(I, 's2', { url: page.url(), chips: (t.match(/As of.{0,200}/i) || [''])[0], heads: await heads(page), rows: await tableRows(page) }); await shot(page, I, 's2-ar-aging');
    const w = (await woId(s, 'S2-43586'))!; await openFinance(page, w); F(I, 's3', (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0]); await shot(page, I, 's3-finance'); F(I, 's4', await pdfFacts(page, I, 's4-pdf'));
    F(I, 'design', (await call(s, '/api/organizations/invoice-settings/view')).j?.data?.documentDesign); }); });

  test('i296851 · a credit on a before-release invoice leaves sales as today @i296851', async ({ s, page }) => { const I = 'i296851'; await guard(I, page, async () => {
    const cid = (await custId(s, 'Test-SV-12289 BT-REL-3 Fleet'))!; const day = edmToday(); F(I, 'day', day); const R = facts[I].records || {};
    F(I, 's1all', await salesByCustomer(page, I, 's1-sales-today-all', day)); F(I, 's1', await salesByCustomer(page, I, 's1b-sales-today-rel3', day, cid));
    const id = (await woId(s, 'S2-43575'))!; await openFinance(page, id); F(I, 's2', summary(await mainText(page))); await shot(page, I, 's2-finance');
    if (!R.credited) { F(I, 's3', await finMenu(page)); await shot(page, I, 's3-menu'); await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Issue Credit\s*$/ }).first().click(); await page.waitForTimeout(3500); const d = dlg(page);
      F(I, 's4', { text: norm(await d.innerText()).slice(0, 900), ticks: await ticks(d) }); await shot(page, I, 's4-credit-window');
      for (const r of await d.locator('tr').filter({ has: page.locator('.q-checkbox') }).all()) { const tx = norm(await r.innerText()); const on = await r.locator('[aria-checked]').first().getAttribute('aria-checked').catch(() => null);
        const want = tx.includes('1616-20-20'); if (/\$/.test(tx) && ((want && on !== 'true') || (!want && on === 'true'))) { await r.locator('.q-checkbox').first().click(); await page.waitForTimeout(900); } }
      F(I, 's5', await ticks(d)); await shot(page, I, 's5-part-two-only');
      await d.getByText(/Issue Store Credit|Store Credit/).first().click().catch(() => {}); await page.waitForTimeout(800); await d.locator('label').filter({ hasText: /Reason/ }).locator('input, textarea').first().fill('ZZAUTOTEST returned part').catch(() => {});
      F(I, 's6', norm(await d.innerText()).slice(0, 900)); await shot(page, I, 's6-store-credit');
      await d.locator('button:enabled').filter({ hasText: /^\s*Issue Credit\s*$/i }).last().click(); await page.waitForTimeout(6000); F(I, 's7toasts', await toasts(page)); R.credited = hm(); F(I, 'records', R); }
    await openFinance(page, id); const ft = await mainText(page); F(I, 's7', { dialogs: await page.locator('.q-dialog:visible').count(), credit: (ft.match(/.{0,60}(CM2-\d+|Credit).{0,120}/i) || [''])[0], summary: summary(ft) }); await toSummary(page); await shot(page, I, 's7-finance-after-credit');
    F(I, 's8all', await salesByCustomer(page, I, 's8-sales-today-all', day)); F(I, 's8', await salesByCustomer(page, I, 's8b-sales-today-rel3', day, cid)); }); });

  test('i309188 · payment after Change Customer settles the original invoice @i309188', async ({ s, page }) => { const I = 'i309188'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43587'))!; const v = await view(s, id); F(I, 'pre', { id, status: v.status, customer: v.company_name, balance: v.invoice_balance });
    await openJob(page, id); F(I, 's1', (await mainText(page)).slice(0, 200)); await shot(page, I, 's1-work-order');
    const O = 'Test-SV-12289 BT-REL-12 Original', N = 'Test-SV-12289 BT-REL-12 New'; await hoverCard(page, O); const n = await changeBtn(page).count();
    F(I, 's2pre', { changeCustomerButtons: n, enabled: n ? await changeBtn(page).isEnabled().catch(() => null) : null, card: await cardText(page) }); await shot(page, I, 's2a-card-hover');
    if (!n || v.company_name !== O) return;   // nothing irreversible is done when the button is not there
    await changeBtn(page).click(); await page.waitForTimeout(2500); const d = dlg(page); await shot(page, I, 's2-change-window'); F(I, 's2', norm(await d.innerText()).slice(0, 500));
    const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(N); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: N }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(1200); }
    F(I, 's3', norm(await cf.innerText().catch(() => ''))); await shot(page, I, 's3-new-picked');
    await d.getByRole('button', { name: /update customer|save|confirm/i }).last().click(); await page.waitForTimeout(1500); const seen = [(await toasts(page)).join(' | ')]; await page.waitForTimeout(2500);
    for (let i = 0; i < 2; i++) { const c = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await c.count()) { await c.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(3000); seen.push((await toasts(page)).join(' | ')); } }
    await openJob(page, id); const v2 = await view(s, id); F(I, 's4', { toasts: seen.filter(Boolean), customer: v2.company_name, card: await cardText(page) }); await shot(page, I, 's4-card-new');
    if (v2.company_name !== N) return;
    await openFinance(page, id); await toSummary(page); F(I, 's5', summary(await mainText(page))); await shot(page, I, 's5-finance');
    await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); const pd = dlg(page); F(I, 's6', norm(await pd.innerText()).slice(0, 700)); await shot(page, I, 's6-payment-window');
    await pd.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(800);
    F(I, 's7', await pd.locator('input[aria-label="Payment method"]').inputValue().catch(() => null)); await shot(page, I, 's7-method');
    const amt = pd.locator('input[aria-label*="Amount" i], label:has-text("Amount") input').first(); if (await amt.count()) { await amt.fill('100.00'); await page.waitForTimeout(800); }
    F(I, 's8', { amount: await amt.inputValue().catch(() => null), text: norm(await pd.innerText()).slice(0, 500) }); await shot(page, I, 's8-amount');
    await pd.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await page.waitForTimeout(6000); const t9 = await toasts(page);
    await openFinance(page, id); await toSummary(page); const v3 = await view(s, id); F(I, 's9', { toasts: t9, balance: v3.invoice_balance, summary: summary(await mainText(page)) }); await shot(page, I, 's9-finance-paid');
    for (const [k, nm] of [['s10', O], ['s11', N]] as const) { const c = (await custId(s, nm))!; await tab(page, c, 'Payments'); F(I, k, { heads: await heads(page), rows: (await tableRows(page)).slice(0, 10) }); await shot(page, I, `${k}-payments-${k === 's10' ? 'original' : 'new'}`); } }); });

  // 16 Dec 2026: case 10005484 v5 (QA lead: rewrite like the 10 Dec invoiced-Change-Customer tests) — reverse first, Change Customer, invoice again, pay.
  test('i309188v5 · reverse, Change Customer, invoice again; the new customer pays @i309188v5', async ({ s, page }) => { const I = 'i309188v5'; await guard(I, page, async () => {
    const O = 'Test-SV-12289 BT-REL-12 Original', N = 'Test-SV-12289 BT-REL-12 New';
    const id = (await woId(s, 'S2-43587'))!; const v = await view(s, id); F(I, 'pre', { id, status: v.status, customer: v.company_name, balance: v.invoice_balance });
    const resumed = /complete/i.test(String(v.status)) && v.company_name === O;   // a run that stopped after Reverse resumes here (16 Dec)
    if (!resumed && (!/invoiced/i.test(String(v.status)) || v.company_name !== O)) { F(I, 'stop', 'precondition not met (not Invoiced for the Original) — nothing done'); return; }
    { const ncid = await custId(s, N); if (ncid) { const cs = await call(s, `/api/customers/${ncid}/contacts?per_page=100`); const d = cs.j?.data; const n = (Array.isArray(d) ? d : (d?.collection || d?.data || [])).length; F(I, 'newContacts', n); if (!n) await contact(s, ncid, 'BT-REL-12', 'New Contact'); } else F(I, 'newCustomer', 'not found by name'); }
    F(I, 'resumed', resumed);
    if (!resumed) {
    await openJob(page, id); F(I, 's1', (await mainText(page)).slice(0, 220)); await openFinance(page, id); await toSummary(page); F(I, 's1fin', summary(await mainText(page))); await shot(page, I, 's1-invoiced-finance');
    await openJob(page, id); await hoverCard(page, O); F(I, 's2', { changeCustomerButtons: await changeBtn(page).count(), billTo: await billToState(page), card: await cardText(page) }); await shot(page, I, 's2-card-no-change');
    await openFinance(page, id); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
    F(I, 's3found', found); if (!found) return; await page.waitForTimeout(1500); const rd = dlg(page); F(I, 's3', norm(await rd.innerText()).slice(0, 400)); await shot(page, I, 's3-confirm-reverse');
    await rd.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(6000); const v4 = await view(s, id);
    await openJob(page, id); F(I, 's4', { status: v4.status, billTo: await billToState(page), card: await cardText(page) }); await shot(page, I, 's4-complete-unlocked');
    } else { await openJob(page, id); await shot(page, I, 's4-complete-unlocked'); }
    await hoverCard(page, O); await changeBtn(page).click(); await page.waitForTimeout(2500); const d = dlg(page); F(I, 's5', norm(await d.innerText()).slice(0, 400)); await shot(page, I, 's5-change-window');
    const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await page.waitForTimeout(1500); await cf.locator('input').fill(N); await page.waitForTimeout(2500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: N }).first().click(); await page.waitForTimeout(2000);
    const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await page.waitForTimeout(2000); const op = page.locator('.q-menu:visible .q-item').first(); if (await op.count()) await op.click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(1000); }
    await d.getByRole('button', { name: /update customer|save|confirm/i }).last().click(); await page.waitForTimeout(1500); const seen = [(await toasts(page)).join(' | ')]; await page.waitForTimeout(2500);
    for (let i = 0; i < 2; i++) { const c = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await c.count()) { await c.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(2500); } }
    await openJob(page, id); const v6 = await view(s, id); F(I, 's6', { toasts: seen.filter(Boolean), customer: v6.company_name, billTo: await billToState(page), card: await cardText(page) }); await shot(page, I, 's6-card-new');
    if (v6.company_name !== N) return;
    await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000);
    let pd = dlg(page); const hasWin = await pd.count(); F(I, 's7', { paymentWindow: hasWin, text: hasWin ? norm(await pd.innerText()).slice(0, 600) : '' }); await shot(page, I, 's7-invoice-payment-window');
    if (!hasWin) { await openFinance(page, id); await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); pd = dlg(page); }
    await pd.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(1000);
    F(I, 's8', await pd.locator('input[aria-label="Payment method"]').inputValue().catch(() => null)); await shot(page, I, 's8-method');
    const amt = pd.locator('input[aria-label*="Amount" i], label:has-text("Amount") input').first(); if (await amt.count()) { await amt.fill('100.00'); await page.waitForTimeout(800); }
    F(I, 's9', { amount: await amt.inputValue().catch(() => null), text: norm(await pd.innerText()).slice(0, 500) }); await shot(page, I, 's9-amount');
    await pd.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await page.waitForTimeout(6000); const t10 = await toasts(page);
    await openFinance(page, id); await toSummary(page); const v10 = await view(s, id); F(I, 's10', { toasts: t10, balance: v10.invoice_balance, status: v10.status, summary: summary(await mainText(page)), invoice: (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0] }); await shot(page, I, 's10-finance-paid');
    for (const [k, nm] of [['s11', N], ['s12', O]] as const) { const c = (await custId(s, nm))!; await tab(page, c, 'Payments'); F(I, k, { heads: await heads(page), rows: (await tableRows(page)).slice(0, 10) }); await shot(page, I, `${k}-payments-${k === 's11' ? 'new' : 'original'}`); }
  }); });

  // 16 Dec 2026, redo of steps 7-12 of 10005484 v5 on the SAME work order (the first run waited only 6 s after Create Invoice — the invoice was still being made —
  // and paid the full $105.00 because BT-REL-12 New is not tax exempt; the case's $100.00 assumes both customers exempt). Steps 1-6 cannot be redone: they need the
  // invoice made BEFORE the release, already reversed at 16:53. Route: delete New's payment (reason ZZAUTOTEST) -> Reverse -> New's Taxes = Exempt -> Create Invoice
  // (watch up to 25 s for the payment window) -> 100.00 -> Make Payment -> Payments tabs of New and Original.
  test('i309188v5r · steps 7-12 again on the same work order, new customer tax exempt @i309188v5r', async ({ s, page }) => { const I = 'i309188v5r'; await guard(I, page, async () => {
    const O = 'Test-SV-12289 BT-REL-12 Original', N = 'Test-SV-12289 BT-REL-12 New';
    const id = (await woId(s, 'S2-43587'))!; let v = await view(s, id); F(I, 'pre', { id, status: v.status, customer: v.company_name, balance: v.invoice_balance });
    if (v.company_name !== N) { F(I, 'stop', 'work order is not on BT-REL-12 New — nothing done'); return; }
    const ncid = (await custId(s, N))!; const ocid = (await custId(s, O))!;
    if (/paid/i.test(String(v.status))) {
      await tab(page, ncid, 'Payments'); await shot(page, I, 'r0-payments-before-delete');
      const pr = page.locator('main tbody tr').filter({ hasText: /105\.00/ }).first(); await pr.locator('i').filter({ hasText: /more_vert|delete/ }).last().click(); await page.waitForTimeout(1200);
      await page.locator('.q-menu:visible .q-item').filter({ hasText: /Delete/ }).first().click().catch(() => {}); await page.waitForTimeout(2000);
      for (let k = 0; k < 3; k++) { const win = page.locator('.q-dialog:visible').last(); if (!(await win.waitFor({ timeout: k ? 6000 : 15000 }).then(() => true).catch(() => false))) break;
        const rs = win.getByRole('textbox', { name: /Reason/ }).first(); if (await rs.count()) { await rs.fill('ZZAUTOTEST redo of steps 7-12'); await page.waitForTimeout(500); }
        const go = win.locator('button').filter({ hasText: /^\s*(Reverse|Delete|Yes|Confirm)\s*$/i }).last(); if (!(await go.count())) break; await go.click(); await page.waitForTimeout(4000); }
      v = await view(s, id); F(I, 'r0', { status: v.status, balance: v.invoice_balance, toasts: await toasts(page) }); await shot(page, I, 'r0-payment-deleted');
    }
    if (/invoiced|unpaid/i.test(String(v.status))) {
      await openFinance(page, id); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
      for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await page.keyboard.press('Escape'); }
      F(I, 'r1found', found); if (!found) { await shot(page, I, 'r1-no-reverse'); return; } await page.waitForTimeout(1500); const rd = dlg(page); F(I, 'r1', norm(await rd.innerText()).slice(0, 300));
      await rd.locator('button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await page.waitForTimeout(6000); v = await view(s, id); F(I, 'r1after', { status: v.status }); await openJob(page, id); await shot(page, I, 'r1-reversed');
    }
    if (!/complete/i.test(String(v.status))) { F(I, 'stop', 'not Complete after delete + reverse: ' + v.status); return; }
    { const d = await editCustomer(page, ncid); const tf = d.locator('label').filter({ hasText: /^\s*Taxes/ }).first(); await tf.click(); await page.waitForTimeout(1500); await tf.locator('input').first().fill('Exempt').catch(() => {}); await page.waitForTimeout(2000);
      // the Taxes list is long (E2E taxes first) — filter by typing, then match loosely (16 Dec 18:58: '^Exempt$' found nothing in view)
      await page.locator('.q-menu:visible .q-item').filter({ hasText: /Exempt/ }).first().click(); await page.waitForTimeout(1000); await shot(page, I, 'r2-new-tax-exempt'); await saveCustomerWindow(page); await page.waitForTimeout(1500);
      F(I, 'r2', { exempt: /Exempt/.test(JSON.stringify((await call(s, '/api/customers/view/' + ncid)).j?.data || {})) }); }
    await openJob(page, id); await hoverCard(page, N); F(I, 's6', { customer: (await view(s, id)).company_name, billTo: await billToState(page), card: await cardText(page) }); await shot(page, I, 's6-card-new');
    await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click();
    let pd = dlg(page); let waited = 0; for (; waited < 25 && !(await pd.count()); waited++) await page.waitForTimeout(1000);
    await page.waitForTimeout(1500); const hasWin = await pd.count(); F(I, 's7', { paymentWindow: hasWin, seconds: waited, text: hasWin ? norm(await pd.innerText()).slice(0, 600) : '', number: (await view(s, id)).display_number }); await shot(page, I, 's7-payment-window');
    if (!hasWin) { await openFinance(page, id); await page.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await page.waitForTimeout(3000); pd = dlg(page); F(I, 's7fallback', 'opened with New Payment'); }
    await pd.locator('input[aria-label="Payment method"]').click({ force: true }); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(async () => page.locator('.q-menu:visible .q-item').first().click()); await page.waitForTimeout(1000);
    F(I, 's8', await pd.locator('input[aria-label="Payment method"]').inputValue().catch(() => null)); await shot(page, I, 's8-method');
    const amt = pd.locator('tbody input:visible').last(); const hasAmt = await amt.count(); if (hasAmt) { await amt.fill('100.00'); await page.waitForTimeout(800); await page.keyboard.press('Tab'); await page.waitForTimeout(800); }
    F(I, 's9', { amountBox: hasAmt, amount: hasAmt ? await amt.inputValue().catch(() => null) : null, text: norm(await pd.innerText()).slice(0, 500) }); await shot(page, I, 's9-amount');
    await pd.locator('button').filter({ hasText: /^\s*(Make Payment|Submit|Save|Record|Create|Pay)/i }).last().click(); await page.waitForTimeout(6000); const t10 = await toasts(page);
    await openFinance(page, id); await toSummary(page); const v10 = await view(s, id); F(I, 's10', { toasts: t10, balance: v10.invoice_balance, status: v10.status, summary: summary(await mainText(page)), invoice: (await mainText(page)).match(/INV-[A-Z0-9-]+/)?.[0] }); await shot(page, I, 's10-finance-paid');
    for (const [k, c] of [['s11', ncid], ['s12', ocid]] as const) { await tab(page, c, 'Payments'); F(I, k, { heads: await heads(page), rows: (await tableRows(page)).slice(0, 10) }); await shot(page, I, `${k}-payments-${k === 's11' ? 'new' : 'original'}`); }
  }); });

  test('i396671 · Change Customer stays available while a deposit is held @i396671', async ({ s, page }) => { const I = 'i396671'; await guard(I, page, async () => {
    const id = (await woId(s, 'S2-43599'))!; const v = await view(s, id); F(I, 'pre', { id, status: v.status, customer: v.company_name, contact: v.customer_name || v.contact_name });
    await openFinance(page, id); const t = await mainText(page); F(I, 's1', { deposit: (t.match(/\(Deposit\)[^$]*\$[\d.,]+/) || [])[0], summary: summary(t) }); await toSummary(page); await shot(page, I, 's1-finance-deposit'); await toTop(page);
    const S = 'Test-SV-12289 BT-REL-13 Solo'; await hoverCard(page, S); const n = await changeBtn(page).count();
    F(I, 's2', { billTo: await billToState(page), order: await cardOrder(page), card: await cardText(page), changeButtons: n, enabled: n ? await changeBtn(page).isEnabled().catch(() => null) : null, cls: n ? await changeBtn(page).getAttribute('class').catch(() => null) : null }); await shot(page, I, 's2-card');
    if (!n) return; await changeBtn(page).click(); await page.waitForTimeout(2500); const d = dlg(page); F(I, 's3', { customerField: norm(await d.locator('label').filter({ hasText: /Customer/ }).first().innerText().catch(() => '')), text: norm(await d.innerText()).slice(0, 400) }); await shot(page, I, 's3-change-window');
    const cf = d.locator('label').filter({ hasText: /Contact/ }).first(); await cf.click(); await page.waitForTimeout(2000); await page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-REL-13 Contact 2' }).first().click(); await page.waitForTimeout(1500);
    F(I, 's4', norm(await cf.innerText().catch(() => ''))); await shot(page, I, 's4-contact-2');
    await d.getByRole('button', { name: /update customer|save|confirm/i }).last().click(); await page.waitForTimeout(1500); const seen = [(await toasts(page)).join(' | ')]; await page.waitForTimeout(2500);
    for (let i = 0; i < 2; i++) { const c = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await c.count()) { await c.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(3000); seen.push((await toasts(page)).join(' | ')); } }
    await openJob(page, id); const v2 = await view(s, id); F(I, 's5', { toasts: seen.filter(Boolean), dialogs: await page.locator('.q-dialog:visible').count(), card: await cardText(page), billTo: await billToState(page), contact: v2.customer_name || v2.contact_name, customer: v2.company_name }); await shot(page, I, 's5-card-after'); }); });

  test('i296864 · purchase order, statement and reminder send windows @i296864', async ({ s, page }) => { const I = 'i296864'; await guard(I, page, async () => {
    await page.goto(`${APP}/order/35e47c2e-d3ac-4749-bea3-1eb529d53317`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000); await shot(page, I, 's3a-po');
    await page.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await page.waitForTimeout(3500); let d = dlg(page);
    F(I, 's3', { text: norm(await d.innerText()).slice(0, 700), ticks: await ticks(d) }); await shot(page, I, 's3-po-window'); F(I, 's4', { open: await closeDlg(page), toasts: await toasts(page) }); await shot(page, I, 's4-po-closed');
    const cid = '5a442c9d-84c6-4db5-b153-0b1e1d0e89b2'; await tab(page, cid, 'Invoices'); await shot(page, I, 's7a-invoices-tab');
    const em = page.locator('[data-test-id=button_email_statement]'); if (await em.count()) await em.first().click(); else await page.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await page.waitForTimeout(3500); d = dlg(page);
    F(I, 's7', { text: norm(await d.innerText()).slice(0, 700), ticks: await ticks(d) }); await shot(page, I, 's7-statement-window'); F(I, 's8', { open: await closeDlg(page), toasts: await toasts(page) }); await shot(page, I, 's8-statement-closed');
    await page.goto(`${APP}/customers?tab=maintenance`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
    await page.locator('main').getByRole('button', { name: /^\s*(search\s*)?Search\s*$/i }).first().click().catch(() => {}); await page.waitForTimeout(1200);
    await page.locator('main input:visible').first().fill('BT-REG-13').catch(() => {}); await page.waitForTimeout(5000);
    if (/No reminders match/i.test(await mainText(page))) { await page.getByText(/Clear all filters/i).first().click().catch(() => {}); await page.waitForTimeout(4000); }
    const row = page.locator('main tbody tr:visible').filter({ hasText: 'Test-SV-12289 BT-REG-13 Customer' }).first(); F(I, 's11row', norm(await row.innerText().catch(() => ''))); await shot(page, I, 's11a-reminders');
    const pb = row.locator('.q-btn, [role=button], button'); F(I, 's11btns', await pb.count());
    if (await pb.count()) await pb.first().click(); else { const bx = await row.boundingBox(); if (bx) await page.mouse.click(bx.x + bx.width - 213, bx.y + bx.height / 2); }   // the phone button (left of "Create work order")
    await page.waitForTimeout(1800); await shot(page, I, 's11b-phone-menu');
    F(I, 's11menu', await menuItems(page).catch(() => [])); await page.getByRole('button', { name: /Send reminder/i }).first().click().catch(() => {});   // the phone button opens a card: Call · Send reminder · Change contact await page.waitForTimeout(3500); d = dlg(page);
    F(I, 's11', { text: norm(await d.innerText().catch(() => '')).slice(0, 900), ticks: await ticks(d).catch(() => []) }); await shot(page, I, 's11-reminder-window'); F(I, 's11close', await closeDlg(page)); }); });
});

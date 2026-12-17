// zz-stg-relday2.spec.ts — 17 Dec 2026, Staging: two run-62 tests that need records made BEFORE Bill To reached Staging (stg/BEFORE-VALUES-STAGING.md).
//   @r10005192 (item 296846) release day: Edit Customer on customers created before the release — "Test-SV-12289 BT-REL-6 Two Lines" (Address 1 +
//              Address 2 "BT-REL-6 Suite 200") and "Test-SV-12289 BT-REL-6 One Line" (Address 1 only), made 9 Dec on v26.48.3 (stg/s01_rel6.mjs).
//   @r10000887 (item 296857) an imported historical invoice: "Test-SV-12289 BT-AT-5 Import", invoice ZZBT-AT5-0001, 12/01/2026, total $210.00 (import
//              file stg/s09/BT-AT-5-import.csv: one Labor line 200.00 + tax 10.00), imported on screen 15 Dec (stg/s09_import.mjs).
// Sources: Bill To PRD v35 (Confluence 1003585538) S2 (Bill Invoices To in Edit Customer, Address 2 behind "+") and "Out of scope: Historical imports and
// AccountingHub manual invoices. No Bill To; unchanged." TRAPS: the Edit Customer window is opened with the edit_note icon on the customer card; closing
// with x may ask "close this dialog?" (answered, nothing saved); imported invoices are listed only under the Work Orders tab's Status "Imported" filter.
// Pictures + marks: BT_EVRD (default /tmp/claude-0/ev-relday2)/<case>/ in the annotate.py marks.json shape (DPR 2).
import { test, expect } from '../fixtures/test.js';
import { openCustomer, dlg, norm } from '../fixtures/ui.js';
import type { Page } from 'playwright/test';
import fs from 'node:fs';

const TWO = '2214b5ac-c559-4e2b-b70e-7e498395088b', ONE = '9d048fa6-d751-4e46-84c5-1295dd0d5b65', IMP = 'dfeea2d3-53c9-4e1a-a3fe-aff332e91a53';
function ev(c: string, page: Page) { const dir = `${process.env.BT_EVRD || '/tmp/claude-0/ev-relday2'}/${c}/`; fs.mkdirSync(dir, { recursive: true }); const marks: any[] = []; let n = 0;
  return async (tag: string, title: string, m: { loc: any; kind?: string; text: string }[] = []) => { await page.waitForTimeout(700); n++; const f = `${dir}Screenshot-${n}-${tag}.png`; const mk: any[] = [];
    for (const x of m) { let b = null; try { const bb = await x.loc.first().boundingBox({ timeout: 3000 }); b = bb ? [bb.x * 2, bb.y * 2, bb.width * 2, bb.height * 2].map(Math.round) : null; } catch {} mk.push({ b, kind: x.kind || 'good', text: x.text, missing: !b }); }
    await page.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); }; }
const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*(\\$\\s*)?' + label) }).first();
const plusBtn = (page: Page) => dlg(page).locator('button, i').filter({ hasText: /^add$/ }).first();
const a2input = (page: Page) => dlg(page).getByRole('textbox', { name: 'Address 2', exact: true });
const xBtn = (page: Page) => fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first();
async function settle(page: Page) { for (let i = 0; i < 20; i++) { if (!(await dlg(page).locator('.q-spinner, .q-btn--loading').count().catch(() => 0))) break; await page.waitForTimeout(500); } await page.waitForTimeout(800); }
async function openEdit(page: Page) { await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('Edit Customer'); }
async function closeX(page: Page) { await dlg(page).locator('i, button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(1200);
  const cf = page.locator('.q-dialog:visible').filter({ hasText: 'Are you sure you want to close this dialog?' }); if (await cf.count()) { await cf.getByRole('button', { name: /^(yes|close|ok|confirm|discard)/i }).first().click(); await page.waitForTimeout(1000); } }
const bitValue = async (page: Page) => norm(await fld(page, 'Bill Invoices To').innerText().catch(() => ''));

test('10005192 · On release day Edit Customer shows Bill Invoices To and hides an empty Address 2 @r10005192', async ({ page }) => {
  const shot = ev('10005192', page); const F: any = {};
  await openCustomer(page, TWO); await expect(page.locator('main')).toContainText('BT-REL-6 Two Lines');
  await shot('two-lines-page', 'Step 1: the customer page of "Test-SV-12289 BT-REL-6 Two Lines" (made 9 Dec, before the release) opens', [{ loc: page.locator('main').getByText('Test-SV-12289 BT-REL-6 Two Lines').first(), text: 'Customer made before the release' }]);
  await openEdit(page); F.a2 = await a2input(page).inputValue(); F.bit2 = await bitValue(page); F.x2 = await xBtn(page).count();
  await shot('two-lines-edit', 'Step 2: Edit Customer - Address 2 shows "BT-REL-6 Suite 200" with an x beside it; Bill Invoices To reads "This customer"', [{ loc: a2input(page), text: `Address 2: ${F.a2}` }, { loc: xBtn(page), text: 'x button' }, { loc: fld(page, 'Bill Invoices To'), text: `Bill Invoices To: ${F.bit2.replace(/^Bill Invoices To\s*/, '')}` }]);
  expect(F.a2, 'step 2: Address 2 value').toBe('BT-REL-6 Suite 200'); expect(F.x2, 'step 2: x beside Address 2').toBeGreaterThan(0); expect(F.bit2, 'step 2: Bill Invoices To').toMatch(/This customer/i);
  await closeX(page); F.closed3 = await page.locator('.q-dialog:visible').count(); await shot('closed', 'Step 3: the window closes', []); expect(F.closed3).toBe(0);
  await openCustomer(page, ONE); await expect(page.locator('main')).toContainText('BT-REL-6 One Line');
  await shot('one-line-page', 'Step 4: the customer page of "Test-SV-12289 BT-REL-6 One Line" (made 9 Dec, before the release) opens', [{ loc: page.locator('main').getByText('Test-SV-12289 BT-REL-6 One Line').first(), text: 'Customer made before the release' }]);
  await openEdit(page); F.a2hidden = await a2input(page).count(); F.plus = await plusBtn(page).count(); F.bit5 = await bitValue(page);
  await shot('one-line-edit', 'Step 5: Edit Customer - Address 2 is hidden and a + button shows beside Address 1; Bill Invoices To reads "This customer"', [{ loc: plusBtn(page), text: '+ beside Address 1 (Address 2 hidden)' }, { loc: fld(page, 'Bill Invoices To'), text: `Bill Invoices To: ${F.bit5.replace(/^Bill Invoices To\s*/, '')}` }]);
  expect(F.a2hidden, 'step 5: Address 2 hidden').toBe(0); expect(F.plus, 'step 5: + button').toBeGreaterThan(0); expect(F.bit5).toMatch(/This customer/i);
  await plusBtn(page).hover(); await page.waitForTimeout(800); F.tip = norm(await page.locator('.q-tooltip:visible').innerText().catch(() => ''));
  await shot('tooltip', `Step 6: hovering the + shows the tooltip "${F.tip}"`, [{ loc: page.locator('.q-tooltip:visible'), text: `Tooltip: ${F.tip}` }]); expect(F.tip).toBe('Add Address 2');
  await plusBtn(page).click(); await page.waitForTimeout(800); F.a2empty = await a2input(page).inputValue().catch(() => 'MISSING');
  await shot('a2-empty', 'Step 7: an empty Address 2 field shows', [{ loc: a2input(page), text: 'Empty Address 2 field' }]); expect(F.a2empty).toBe('');
  await closeX(page); F.closed8 = await page.locator('.q-dialog:visible').count(); await shot('closed-2', 'Step 8: the window closes without saving', []); expect(F.closed8).toBe(0);
  await openEdit(page); F.a2hidden9 = await a2input(page).count(); F.plus9 = await plusBtn(page).count();
  await shot('reopened', 'Step 9: Edit Customer again - Address 2 is hidden behind the + button: nothing was saved', [{ loc: plusBtn(page), text: '+ again; Address 2 hidden' }]);
  expect(F.a2hidden9, 'step 9: Address 2 hidden again').toBe(0); expect(F.plus9).toBeGreaterThan(0); await closeX(page);
  F.version = await page.locator('meta[name=app-version]').getAttribute('content').catch(() => null); fs.writeFileSync(`${process.env.BT_EVRD || '/tmp/claude-0/ev-relday2'}/10005192/facts.json`, JSON.stringify(F, null, 1));
});

test('10000887 · An imported historical invoice has no Bill To and keeps its imported values @r10000887', async ({ page }) => {
  const shot = ev('10000887', page); const F: any = {};
  await openCustomer(page, IMP); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Work Orders/ }).first().click(); await page.waitForTimeout(4000);
  await shot('wo-tab', 'Step 1: the customer page of "Test-SV-12289 BT-AT-5 Import" opens on the Work Orders tab', [{ loc: page.locator('.q-tab--active, [role=tab][aria-selected=true]').first(), text: 'Work Orders tab' }]);
  await page.locator('main button, main .q-btn').filter({ hasText: /^\s*Status/ }).first().click(); await page.waitForTimeout(2000);
  await page.locator('.q-menu:visible .q-item, .q-menu:visible [role=checkbox], .q-menu:visible [role=option]').filter({ hasText: /^\s*Imported\s*$/ }).first().click(); await page.waitForTimeout(2000); await page.keyboard.press('Escape'); await page.waitForTimeout(4000);
  const row = page.locator('main tbody tr:visible').filter({ hasText: 'ZZBT-AT5-0001' }).first(); F.row = norm(await row.innerText().catch(() => '')); F.headers = (await page.locator('main thead th:visible').allInnerTexts()).map((t) => norm(t)).filter(Boolean);
  await shot('imported-list', 'Step 2: Status "Imported" - invoice ZZBT-AT5-0001 with the total from the import file ($210.00); the list has no "Customer" column', [{ loc: row, text: `ZZBT-AT5-0001 - ${(F.row.match(/\$[\d,.]+/) || [''])[0]}` }, { loc: page.locator('main thead').first(), text: `Columns: ${F.headers.join(', ')}` }]);
  expect(F.row, 'step 2: the imported invoice').toContain('ZZBT-AT5-0001'); expect(F.row, 'step 2: total from the import file').toContain('210.00'); expect(F.headers.some((h: string) => /^Customer$/i.test(h)), 'step 2: no Customer column').toBeFalsy();
  await row.click(); await page.waitForTimeout(6000); const body = norm(await page.locator('main, .q-dialog:visible').last().innerText().catch(() => '')); F.open = body.slice(0, 1500); F.url = page.url();
  F.hasCustomerBlock = /\bCUSTOMER\b/.test(body) && /BILL TO/i.test(body); F.billTo = /Bill To/i.test(body);
  await shot('imported-open', 'Step 3: the imported invoice opens: it names "Test-SV-12289 BT-AT-5 Import" only, total $210.00, no "Customer" block or second customer', [{ loc: page.getByText('Test-SV-12289 BT-AT-5 Import').last(), text: 'Only this customer is named' }, { loc: page.getByText(/\$210\.00/).last(), text: 'Total $210.00 (import file)' }]);
  fs.writeFileSync(`${process.env.BT_EVRD || '/tmp/claude-0/ev-relday2'}/10000887/facts.json`, JSON.stringify(F, null, 1));
  expect(body, 'step 3: names the customer').toContain('Test-SV-12289 BT-AT-5 Import'); expect(body, 'step 3: total').toContain('210.00'); expect(F.hasCustomerBlock, 'step 3: no Customer block').toBeFalsy();
});

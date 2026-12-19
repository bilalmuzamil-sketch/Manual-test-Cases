// zz-final-recheck.spec.ts — 19 Dec 2026, Bill To FINAL PASS one-off recheck (BT_ONEOFFS=1). Not a test case of its own: it records facts for
// judging 10000650 (Removing Address 2 in Edit Customer saves nothing until Save) after it failed in the final pass on build v26.50.3-1fe21f6:
// the server stored address_2 "" at Save, yet Edit Customer reopened right away still showed the old Address 2 for 20 s.
// Three ways of reopening after the same Save: straight away (as the test), after 10 s, after reloading the page. Each logs what Address 2 shows
// and takes a picture; nothing is asserted, so all three always run. Positive control: before Save, Address 2 shows its value (asserted).
import { test, expect } from '../fixtures/test.js';
import { customer, call, nm } from '../fixtures/api.js';
import { openCustomer, dlg } from '../fixtures/ui.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';
import fs from 'fs';
const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*(\\$\\s*)?' + label) }).first();   // "$ Credit Limit" carries a $ icon first
const help = (page: Page) => dlg(page).locator('text=/New work orders and part sales bill to this customer/').first();
const HELP = "New work orders and part sales bill to this customer. Existing ones don't change.";
const plusBtn = (page: Page) => dlg(page).locator('button, i').filter({ hasText: /^add$/ }).first();
const a2input = (page: Page) => dlg(page).getByRole('textbox', { name: 'Address 2', exact: true });
const xBtn = (page: Page) => fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first();
const items = (page: Page) => page.locator('.q-menu:visible .q-item');
async function settle(page: Page) { for (let i = 0; i < 20; i++) { if (!(await dlg(page).locator('.q-spinner, .q-btn--loading').count().catch(() => 0))) break; await page.waitForTimeout(500); } await page.waitForTimeout(800); }
async function openEdit(page: Page, id?: string) { if (id) await openCustomer(page, id); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('Edit Customer'); }
async function newCustomer(page: Page) { await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(2500); await page.getByRole('button', { name: /new customer/i }).first().click(); await page.waitForTimeout(1500); await settle(page); await expect(dlg(page)).toContainText('New Customer'); }
/** Close the window with its x (the case's "Cancel"); confirm "close this dialog?" when asked. */
async function closeX(page: Page) {
  await dlg(page).locator('i, button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(1200);
  const cf = page.locator('.q-dialog:visible').filter({ hasText: 'Are you sure you want to close this dialog?' });
  if (await cf.count()) { await cf.getByRole('button', { name: /^(yes|close|ok|confirm|discard)/i }).first().click(); await page.waitForTimeout(1000); }
}
const OUT = process.env.BT_EVDIR ? process.env.BT_EVDIR + '/final-recheck-650' : 'test-results/evidence/final-recheck-650'; fs.mkdirSync(OUT, { recursive: true });
async function shows(page: Page) { return (await a2input(page).count()) ? await a2input(page).inputValue() : '(no Address 2 box)'; }
for (const way of ['straight-away', 'after-10s', 'after-reload']) {
  test(`recheck 10000650 · reopen ${way}`, async ({ s, page }) => {
    const c = await customer(s, nm(`BT-F2-5 Addressed ${way}`), null, { address_2: 'BT-F2-5 Unit 7' });
    await openEdit(page, c); await expect(a2input(page)).toHaveValue('BT-F2-5 Unit 7');                     // positive control
    await xBtn(page).click(); await expect(a2input(page)).toHaveCount(0);
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);
    if (way === 'after-10s') await page.waitForTimeout(10_000);
    if (way === 'after-reload') { await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); }
    await openEdit(page); const first = await shows(page); await page.waitForTimeout(5000); const later = await shows(page);
    const server = await call(s, `/api/customers/${c}`).then((r: any) => (r.j?.data ?? r.j)?.address_2).catch((e: any) => 'read failed: ' + e);
    await page.screenshot({ path: `${OUT}/${way}.png` });
    console.log(`RECHECK ${way}: window shows "${first}" on opening, "${later}" 5 s later; server address_2 = ${JSON.stringify(server)}`);
    fs.writeFileSync(`${OUT}/${way}.json`, JSON.stringify({ way, first, later, server, at: new Date().toISOString() }));
    await closeX(page);
  });
}

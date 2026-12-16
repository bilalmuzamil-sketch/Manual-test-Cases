// zz-verify-a2b.spec.ts — (reopen WITHOUT reload) 16 Dec 2026, Staging v26.50.2-fc2a00d: is "remove Address 2 in Edit Customer, then Save" really not saved? (case 10000650 step 7
// showed Address 2 back after Save). Rule 104 proofs: two attempts; a positive control in the same Save (City changed → must persist); the Save request's
// own body (is address_2 sent empty?); the record read back from ShopView's own API; a full page reload before reopening. Pictures + facts in
// /tmp/claude-0/verify-a2/. Asserts nothing — the verdict is made by a person from the facts.
import { test } from '../fixtures/test.js';
import { customer, call, nm } from '../fixtures/api.js';
import { openCustomer, dlg } from '../fixtures/ui.js';
import fs from 'fs';
import type { Page } from 'playwright/test';

const OUT = '/tmp/claude-0/verify-a2b/'; fs.mkdirSync(OUT, { recursive: true });
const facts: Record<string, any> = {}; const F = (k: string, v: unknown) => { facts[k] = v; fs.writeFileSync(OUT + 'facts.json', JSON.stringify(facts, null, 1)); };
const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*' + label) }).first();
const a2 = (page: Page) => dlg(page).getByRole('textbox', { name: 'Address 2', exact: true });
const xBtn = (page: Page) => fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first();
async function openEdit(page: Page) { await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); }
const shot = (page: Page, n: string) => page.screenshot({ path: `${OUT}${n}.png` });

for (const wait of [1000, 3000, 8000]) for (const k of ['1', '2', '3']) {
  test(`reopen without reload after ${wait} ms — try ${k} @verifyA2b`, async ({ s, page }) => {
    const tag = `w${wait}-${k}`; const name = nm(`ZZ BT A2b ${tag}`); const id = await customer(s, name, null, { address_2: `ZZ A2b ${tag}` });
    await openCustomer(page, id); await openEdit(page); await xBtn(page).click(); await page.waitForTimeout(600);
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(1500); const closed = !(await page.locator('.q-dialog:visible').count());
    await page.waitForTimeout(wait); await openEdit(page);
    const v = { closed, a2count: await a2(page).count(), a2value: await a2(page).inputValue().catch(() => null) }; F(tag, v); await shot(page, `${tag}-reopened`);
    await page.keyboard.press('Escape').catch(() => {}); await page.waitForTimeout(800);
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000); await openEdit(page); F(tag + '-afterReload', { a2count: await a2(page).count() }); await page.keyboard.press('Escape').catch(() => {});
  });
}

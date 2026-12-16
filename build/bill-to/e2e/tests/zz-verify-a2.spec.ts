// zz-verify-a2.spec.ts — 16 Dec 2026, Staging v26.50.2-fc2a00d: is "remove Address 2 in Edit Customer, then Save" really not saved? (case 10000650 step 7
// showed Address 2 back after Save). Rule 104 proofs: two attempts; a positive control in the same Save (City changed → must persist); the Save request's
// own body (is address_2 sent empty?); the record read back from ShopView's own API; a full page reload before reopening. Pictures + facts in
// /tmp/claude-0/verify-a2/. Asserts nothing — the verdict is made by a person from the facts.
import { test } from '../fixtures/test.js';
import { customer, call, nm } from '../fixtures/api.js';
import { openCustomer, dlg } from '../fixtures/ui.js';
import fs from 'fs';
import type { Page } from 'playwright/test';

const OUT = '/tmp/claude-0/verify-a2/'; fs.mkdirSync(OUT, { recursive: true });
const facts: Record<string, any> = {}; const F = (k: string, v: unknown) => { facts[k] = v; fs.writeFileSync(OUT + 'facts.json', JSON.stringify(facts, null, 1)); };
const fld = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*' + label) }).first();
const a2 = (page: Page) => dlg(page).getByRole('textbox', { name: 'Address 2', exact: true });
const xBtn = (page: Page) => fld(page, 'Address 2').locator('button, i').filter({ hasText: /^(close|cancel|clear)$/ }).first();
async function openEdit(page: Page) { await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(3000); }
const shot = (page: Page, n: string) => page.screenshot({ path: `${OUT}${n}.png` });

for (const k of ['A', 'B'] as const) {
  test(`verify Address 2 removal is saved — attempt ${k} @verifyA2`, async ({ s, page }) => {
    const name = nm(`ZZ BT A2 check ${k}`); const id = await customer(s, name, null, { address_2: `ZZ A2 ${k} Unit 7` });
    const before = (await call(s, '/api/customers/view/' + id)).j?.data; F(`${k}.before`, { address_1: before?.address_1, address_2: before?.address_2, city: before?.city });
    await openCustomer(page, id); await openEdit(page); F(`${k}.a2shown`, await a2(page).inputValue().catch(() => null)); await shot(page, `${k}-1-edit-open`);
    await xBtn(page).click(); await page.waitForTimeout(800); F(`${k}.a2afterRemove`, await a2(page).count()); await shot(page, `${k}-2-removed`);
    const newCity = k === 'B' ? `ZZCity${k}${Date.now() % 1000}` : null;
    if (newCity) { const c = fld(page, 'City').locator('input'); await c.fill(newCity); }   // positive control: a change in the same Save that must persist
    const req = page.waitForRequest((r) => /\/api\/customers\//.test(r.url()) && ['POST', 'PUT', 'PATCH'].includes(r.method()), { timeout: 20000 }).catch(() => null);
    await dlg(page).getByRole('button', { name: /^save$/i }).click(); const r = await req; await page.waitForTimeout(4000);
    let body: any = null; try { body = r ? JSON.parse(r.postData() || 'null') : null; } catch { body = r?.postData()?.slice(0, 500); }
    const resp = r ? await r.response().catch(() => null) : null;
    F(`${k}.saveRequest`, r ? { method: r.method(), url: r.url().replace(/^https:\/\/[^/]+/, ''), status: resp?.status(), address_2_in_body: body && typeof body === 'object' ? (('address_2' in body) ? body.address_2 : '(not sent)') : body, city_in_body: body?.city } : 'no save request seen');
    F(`${k}.dialogsAfterSave`, await page.locator('.q-dialog:visible').count()); await shot(page, `${k}-3-after-save`);
    const after = (await call(s, '/api/customers/view/' + id)).j?.data; F(`${k}.afterApi`, { address_1: after?.address_1, address_2: after?.address_2, city: after?.city, expectedCity: newCity });
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); await openEdit(page);
    F(`${k}.afterReloadEdit`, { a2count: await a2(page).count(), a2value: await a2(page).inputValue().catch(() => null), city: await fld(page, 'City').locator('input').inputValue().catch(() => null) }); await shot(page, `${k}-4-reopened-after-reload`);
    await page.keyboard.press('Escape').catch(() => {});
  });
}

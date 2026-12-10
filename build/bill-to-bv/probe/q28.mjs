// 10 Dec 2026 — qb1, OUR OWN throwaway records (Rule 107/122): customer "Test-SV-12289 BV Fleet" and its asset "Test-SV-12289 BV Unit";
// then open (do not save) the asset's "Enroll in Schedule" window to read its fields. Re-runnable: skips what already exists.
import { start } from './lib.mjs';
const OUT = 'q28'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const dl = () => page.locator('.q-dialog:visible').last();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 1500);
const C = 'Test-SV-12289 BV Fleet', U = 'Test-SV-12289 BV Unit';
const fields = async () => JSON.stringify(await dl().locator('.q-field').evaluateAll(fs => fs.map(f => (f.querySelector('.q-field__label') || {}).innerText || f.innerText.slice(0, 40))));
const openCust = async () => { await go('/customers?search=' + encodeURIComponent(C)); await page.waitForTimeout(2000); const n = await page.locator('main').getByText(C, { exact: true }).count(); if (!n) return false; await page.locator('main').getByText(C, { exact: true }).first().click(); await page.waitForTimeout(3500); return true; };
await step('customer', async () => { if (await openCust()) { console.log('CUSTOMER EXISTS', page.url()); return; }
  await go('/customers'); await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await page.waitForTimeout(2000);
  await dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /^Name/ }) }).locator('input').first().fill(C);
  await dl().locator('button').filter({ hasText: /^save$/i }).first().click(); await page.waitForTimeout(3500); console.log('MADE CUSTOMER', page.url(), await pop()); await openCust(); });
await step('contact', async () => { await openCust(); await page.locator('main .q-tab', { hasText: /^\s*Contacts/ }).first().click(); await page.waitForTimeout(3000);
  const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean); console.log('CONTACT ROWS', JSON.stringify(rows)); if (rows.some(x => /BV Contact/.test(x))) return;
  await page.locator('main button:visible, main a:visible').filter({ hasText: /(New|Add) Contact/i }).first().click(); await page.waitForTimeout(2000);
  const fill = async (re, v) => { const f = dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: re }) }).locator('input').first(); await f.fill(v); };
  await fill(/^First Name/i, 'Test-SV-12289'); await fill(/^Last Name/i, 'BV Contact'); await dl().locator('button').filter({ hasText: /^\s*save\s*$/i }).first().click(); await page.waitForTimeout(3000);
  console.log('CONTACT AFTER', T(await page.locator('main').innerText()).slice(0, 300)); });
await step('asset', async () => { await openCust(); await page.locator('main .q-tab', { hasText: /^\s*Assets/ }).first().click(); await page.waitForTimeout(3000);
  const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean); console.log('ASSET ROWS', JSON.stringify(rows));
  if (rows.some(x => x.includes('BV Unit') || x.includes('TESTSV12289BV'))) { console.log('ASSET EXISTS'); return; }
  await page.locator('main button:visible').filter({ hasText: /New Asset/i }).first().click(); await page.waitForTimeout(2500); console.log('NEW ASSET FIELDS', await fields()); await dump('new-asset-window');
  const fill = async (re, v) => { const f = dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: re }) }).locator('input').first(); if (await f.count()) { await f.fill(v); return true; } return false; };
  const pick = async (re, typed) => { const f = dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: re }) }).first(); await f.click(); await page.waitForTimeout(1200); if (typed) { await page.keyboard.type(typed); await page.waitForTimeout(2000); }
    const it = page.locator('.q-menu:visible .q-item'); console.log('OPTIONS', re, JSON.stringify((await it.allInnerTexts()).map(T).slice(0, 8))); await it.first().click(); await page.waitForTimeout(1000); };
  await pick(/^Contact/); await pick(/^Make/, 'WESTERN');
  console.log('VIN', await fill(/VIN|Serial/i, 'TESTSV12289BV0001'), 'UNIT', await fill(/^Unit/i, U), 'YEAR', await fill(/^Year/i, '2020'));
  await page.waitForTimeout(1500); await dump('new-asset-filled'); const sv = dl().locator('button').filter({ hasText: /^\s*(save|create|add)\b/i }).last(); console.log('SAVE BTN', await sv.count(), await sv.innerText().catch(() => ''));
  await sv.click(); await page.waitForTimeout(4000); console.log('AFTER SAVE', page.url(), await pop()); await dump('after-asset-save', true); });
await step('enroll-window', async () => { await openCust(); await page.locator('main .q-tab', { hasText: /^\s*Assets/ }).first().click(); await page.waitForTimeout(3000);
  await page.locator('main tbody tr:visible').filter({ hasText: /BV Unit|TESTSV12289BV/ }).first().locator('td').nth(1).click({ force: true }); await page.waitForTimeout(4500); console.log('ASSET PAGE', page.url());
  await page.locator('main .q-tab', { hasText: /^\s*Maintenance/ }).first().click(); await page.waitForTimeout(3000); console.log('MAINT TAB', T(await page.locator('main').last().innerText()).slice(-600));
  await page.locator('main button:visible').filter({ hasText: /Enroll in Schedule/i }).first().click(); await page.waitForTimeout(2500); console.log('ENROLL WINDOW', await pop()); console.log('ENROLL FIELDS', await fields()); await dump('enroll-window');
  await page.keyboard.press('Escape'); await page.waitForTimeout(800); });
await r.browser?.close?.(); process.exit(0);

// 10 Dec 2026 — staging, OUR OWN new records (Rule 122), QA lead approved his "+bt" mail alias for portal test contacts (address passed in
// PORTAL_EMAIL, never written to the repo): customer "Test-SV-12289 Portal Payer" with contact "Test-SV-12289 Portal Contact" whose
// "Customer Portal Access" is ticked. Re-runnable: reuses the customer/contact if present. Touches no before-release record.
import { start } from './lib.mjs';
import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; if (!EMAIL) { console.error('PORTAL_EMAIL missing'); process.exit(2); }
const OUT = 'p47'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const OUTR = {};
const mask = s => s.split(EMAIL).join('<alias>');
const dl = () => page.locator('.q-dialog:visible').last(); const pop = async () => mask(T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | '))).slice(0, 1200);
const C = 'Test-SV-12289 Portal Payer';
console.log('LOCATION', await K.ensureLoc());
const openCust = async () => { await page.goto('https://app.staging.shopview.com/customers?search=' + encodeURIComponent(C)); await page.waitForTimeout(4000); const n = await page.locator('main').getByText(C, { exact: true }).count(); if (!n) return false; await page.locator('main').getByText(C, { exact: true }).first().click(); await page.waitForTimeout(4000); return true; };
await step('customer', async () => { if (await openCust()) { console.log('CUSTOMER EXISTS', page.url()); return; }
  await page.goto('https://app.staging.shopview.com/customers'); await page.waitForTimeout(4000); await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await page.waitForTimeout(2500);
  await dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /^Name/ }) }).locator('input').first().fill(C); await dl().locator('button').filter({ hasText: /^\s*save\s*$/i }).first().click(); await page.waitForTimeout(4000);
  console.log('AFTER CUSTOMER SAVE', await pop()); if (await page.locator('.q-dialog:visible').count()) await page.keyboard.press('Escape'); await page.waitForTimeout(1000); console.log('OPEN', await openCust(), page.url()); });
await step('contact', async () => { await openCust(); await page.locator('main .q-tab', { hasText: /^\s*Contacts/ }).first().click(); await page.waitForTimeout(3500);
  const rows = (await page.locator('main tbody tr').allInnerTexts()).map(x => mask(T(x))).filter(Boolean); console.log('CONTACT ROWS', JSON.stringify(rows)); if (rows.some(x => /Portal Contact/.test(x))) { console.log('CONTACT EXISTS'); return; }
  await page.locator('main button:visible, main a:visible').filter({ hasText: /(New|Add) Contact/i }).first().click(); await page.waitForTimeout(2500);
  const tid = id => dl().locator(`[data-test-id="${id}"]`).locator('xpath=descendant-or-self::input').first(); /* test ids from ContactDialog.vue at staging commit 12d4bd99 */
  await tid('input_first_name').fill('Test-SV-12289'); await tid('input_last_name').fill('Portal Contact'); await tid('input_email').fill(EMAIL); await page.waitForTimeout(1200);
  const box = dl().locator('[data-test-id="input_checkbox_has_portal_access"]'); console.log('PORTAL BOX', await box.count(), await box.getAttribute('aria-checked').catch(() => null), await box.getAttribute('aria-disabled').catch(() => null));
  await box.click(); await page.waitForTimeout(1500); console.log('PORTAL BOX AFTER', await box.getAttribute('aria-checked').catch(() => null), await pop());
  await dl().locator('[data-test-id="button_confirm_dialog"]').first().click(); await page.waitForTimeout(4000); console.log('AFTER CONTACT SAVE', await pop());
  if (await page.locator('.q-dialog:visible').count()) { console.log('DIALOG STILL OPEN'); }
  OUTR.savedAt = new Date().toISOString(); fs.writeFileSync('records-p47.json', JSON.stringify(OUTR, null, 1));
  const rows2 = (await page.locator('main tbody tr').allInnerTexts()).map(x => mask(T(x))).filter(Boolean); console.log('CONTACT ROWS AFTER', JSON.stringify(rows2)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);

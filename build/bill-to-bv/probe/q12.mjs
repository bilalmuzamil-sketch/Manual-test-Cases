// Label check with throwaway data (Rule 107/122): make "Test-SV-12289 Payer" and "Test-SV-12289 Branch" (Branch bills to Payer), try Delete on Payer
// to see the Confirmation window and the window that stops it, then delete both. Nothing else is touched.
import { start } from './lib.mjs';
const OUT = 'q12'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const dl = () => page.locator('.q-dialog:visible').last();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 700);
const P = 'Test-SV-12289 Payer', BR = 'Test-SV-12289 Branch';
const newCust = async (name, payer) => { await go('/customers'); await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await page.waitForTimeout(2000);
  await dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /^Name/ }) }).locator('input').first().fill(name);
  if (payer) { const f = dl().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /Bill Invoices To/ }) }).first(); await f.click(); await page.waitForTimeout(800); await page.keyboard.type(payer); await page.waitForTimeout(2000); await page.locator('.q-menu:visible .q-item').filter({ hasText: payer }).first().click(); await page.waitForTimeout(800); }
  await dl().locator('button').filter({ hasText: /^save$/i }).first().click(); await page.waitForTimeout(3000); console.log('MADE', name, page.url(), await pop()); };
const openCust = async (name) => { await go('/customers?search=' + encodeURIComponent(name)); await page.waitForTimeout(1500); await page.locator('main').getByText(name, { exact: true }).first().click(); await page.waitForTimeout(3000); console.log('OPEN', name, page.url()); };
const delCust = async (name, tag) => { await openCust(name); await page.locator('i:visible').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2000);
  const d = dl().locator('button').filter({ hasText: /^delete$/i }).first(); await d.scrollIntoViewIfNeeded(); await d.click(); await page.waitForTimeout(2500); console.log(tag, 'AFTER DELETE', await pop()); await dump(tag + '-after-delete');
  const c = page.locator('.q-dialog:visible').last().locator('button').filter({ hasText: /^delete$/i }); if (await c.count()) { await c.last().click(); await page.waitForTimeout(3000); console.log(tag, 'AFTER CONFIRM', await pop(), page.url()); await dump(tag + '-after-confirm'); } };
await step('make', async () => { await newCust(P); await newCust(BR, P); });
await step('payer-delete-blocked', async () => { await delCust(P, 'payer'); const t = await pop(); console.log('BLOCKED HAS REMOVE', /Remove As Default Bill To/i.test(t)); for (let i = 0; i < 3; i++) { const c = page.locator('.q-dialog:visible button').filter({ hasText: /^(close|cancel)$/i }); if (await c.count()) await c.first().click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(600); } });
await step('cleanup-branch', async () => { await delCust(BR, 'branch'); });
await step('cleanup-payer', async () => { await delCust(P, 'payer2'); });
await step('verify', async () => { for (const n of [P, BR]) { await go('/customers?search=' + encodeURIComponent(n)); await page.waitForTimeout(1500); console.log('LEFT', n, await page.locator('main').getByText(n, { exact: true }).count()); } });
await r.browser.close();

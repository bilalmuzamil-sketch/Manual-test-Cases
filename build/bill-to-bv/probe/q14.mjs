// Continue q12: Delete -> Confirmation -> Delete on "Test-SV-12289 Payer" (expect the window that stops it), then delete Branch then Payer. Throwaway data only.
import { start } from './lib.mjs';
const OUT = 'q14'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 800);
const P = 'Test-SV-12289 Payer', BR = 'Test-SV-12289 Branch';
const openCust = async (name) => { await go('/customers?search=' + encodeURIComponent(name)); await page.waitForTimeout(1500); await page.locator('main').getByText(name, { exact: true }).first().click(); await page.waitForTimeout(3000); };
const delCust = async (name, tag) => { await openCust(name); await page.locator('i:visible').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2000);
  const conf = page.locator('.q-dialog:visible').filter({ hasText: 'Are you sure you want to delete this company?' });
  for (let i = 0; i < 4 && !(await conf.count()); i++) { await page.locator('.q-dialog:visible').filter({ hasText: 'Edit Customer' }).locator('button').filter({ hasText: /^delete$/i }).first().click(); await page.waitForTimeout(2500); }
  console.log(tag, 'CONF', await conf.count()); await conf.locator('button').filter({ hasText: /^delete$/i }).click(); await page.waitForTimeout(3500); const t = await pop(); console.log(tag, 'AFTER CONFIRM', t, page.url()); await dump(tag + '-after-confirm'); return t; };
await step('payer-blocked', async () => { const t = await delCust(P, 'payer'); console.log('HAS REMOVE', /Remove As Default Bill To/i.test(t)); const c = page.locator('.q-dialog:visible button').filter({ hasText: /^(close|cancel)$/i }); while (await c.count()) { await c.first().click(); await page.waitForTimeout(700); } });
await step('del-branch', async () => { await delCust(BR, 'branch'); });
await step('del-payer', async () => { await delCust(P, 'payer2'); });
await step('verify', async () => { for (const n of [P, BR]) { await go('/customers?search=' + encodeURIComponent(n)); await page.waitForTimeout(1500); console.log('LEFT', n, await page.locator('main').getByText(n, { exact: true }).count()); } });
await r.browser.close();
